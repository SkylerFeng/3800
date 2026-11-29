package edu.aiia.glasses;

import java.io.EOFException;
import java.io.IOException;
import java.io.InputStream;
import java.net.SocketTimeoutException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.concurrent.TimeUnit;
import java.util.function.LongSupplier;
import java.util.zip.CRC32;

/** Reader for the existing XIAO v3 protocol. All sample ages use the receiving phone's clock. */
final class TelemetryWire {
    static final int DISTANCE_TTL_MS = 3000;
    static final int IMU_TTL_MS = 2000;
    private static final int MAX_PAYLOAD = 65536;

    static void read(InputStream input, Samples samples, LongSupplier clock) throws IOException {
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(4);
        ByteBuffer header = bytes(input, 28, deadline);
        if (header.getInt() != 0x4f414958 || header.get() != 3) {
            throw new IOException("眼镜遥测协议版本不匹配");
        }
        int type = header.get() & 255;
        boolean error = (header.getShort() & 2) != 0;
        header.getInt();  // sequence
        header.getLong(); // device clock, unrelated to phone sample age
        int size = header.getInt();
        long expectedCrc = Integer.toUnsignedLong(header.getInt());
        if (size < 0 || size > MAX_PAYLOAD) throw new IOException("眼镜数据长度无效");
        ByteBuffer data = bytes(input, size, deadline);
        CRC32 crc = new CRC32();
        crc.update(data.array());
        if (crc.getValue() != expectedCrc) throw new IOException("眼镜数据校验失败");
        long now = clock.getAsLong();
        switch (type) {
            case 0x10:
                requireSize(size, 28);
                samples.imuAt = now;
                double norm = 0;
                for (int i = 0; i < 4; i++) {
                    double value = data.getFloat();
                    norm += value * value;
                }
                samples.roll = data.getFloat();
                samples.pitch = data.getFloat();
                samples.yaw = data.getFloat();
                samples.imuValid = !error && norm > .25 && norm < 2.25
                        && Float.isFinite(samples.roll) && Float.isFinite(samples.pitch)
                        && Float.isFinite(samples.yaw);
                break;
            case 0x11:
                requireSize(size, 8);
                samples.distanceAt = now;
                samples.distanceMm = Short.toUnsignedInt(data.getShort());
                data.getShort(); // raw sensor units
                int status = data.get() & 255;
                int unit = data.get() & 255;
                samples.distanceStatus = error || unit > 1 || (status == 1
                        && (samples.distanceMm == 0 || samples.distanceMm == 65535)) ? 4 : status;
                break;
            case 0x13:
                requireSize(size, 12);
                samples.healthAt = now;
                samples.sensorFlags = error ? 0 : data.get(9) & 255;
                break;
            default:
                // Other frames share the connection, including board microphone PCM.
        }
    }

    private static void requireSize(int size, int expected) throws IOException {
        if (size != expected) throw new IOException("眼镜传感器帧格式无效");
    }

    private static ByteBuffer bytes(InputStream input, int size, long deadline) throws IOException {
        byte[] data = new byte[size];
        int offset = 0;
        while (offset < size) {
            if (System.nanoTime() >= deadline) throw new SocketTimeoutException();
            int count = input.read(data, offset, size - offset);
            if (count < 0) throw new EOFException();
            offset += count;
        }
        return ByteBuffer.wrap(data).order(ByteOrder.LITTLE_ENDIAN);
    }

    static final class Samples {
        long imuAt = -1, distanceAt = -1, healthAt = -1;
        boolean imuValid;
        float roll, pitch, yaw;
        int distanceMm, distanceStatus, sensorFlags;

        void copyFrom(Samples source) {
            imuAt = source.imuAt;
            distanceAt = source.distanceAt;
            healthAt = source.healthAt;
            imuValid = source.imuValid;
            roll = source.roll;
            pitch = source.pitch;
            yaw = source.yaw;
            distanceMm = source.distanceMm;
            distanceStatus = source.distanceStatus;
            sensorFlags = source.sensorFlags;
        }

        int cadence(long now) {
            if (distanceAt < 0 || now - distanceAt >= DISTANCE_TTL_MS || distanceStatus != 1) return 0;
            if (distanceMm <= 300) return 200;
            if (distanceMm <= 500) return 450;
            if (distanceMm <= 800) return 850;
            return 0;
        }

        String sonar(long now) {
            if (distanceAt < 0) return (healthAt >= 0 && now - healthAt < 5000 && (sensorFlags & 2) == 0)
                    ? "未就绪" : "等待数据";
            if (now - distanceAt >= DISTANCE_TTL_MS) return "数据过期";
            switch (distanceStatus) {
                case 0: return "等待数据";
                case 1:
                    if (distanceMm < 20) return "低于测距下限 · 快响";
                    if (distanceMm > 20000) return "超出测距范围";
                    int cadence = cadence(now);
                    String band = cadence == 200 ? "快响" : cadence == 450 ? "中速" : cadence == 850 ? "慢响" : "未触发";
                    return String.format(java.util.Locale.ROOT, "%.1f cm · %s", distanceMm / 10.0, band);
                case 2: return "无有效回波";
                case 3: return "回波受干扰";
                default: return "数据异常";
            }
        }

        String imu(long now) {
            if (imuAt < 0) return (healthAt >= 0 && now - healthAt < 5000 && (sensorFlags & 1) == 0)
                    ? "未就绪" : "等待数据";
            if (now - imuAt >= IMU_TTL_MS) return "数据过期";
            if (!imuValid) return "数据异常";
            return String.format(java.util.Locale.ROOT, "横滚 %.0f°  俯仰 %.0f°  偏航 %.0f°",
                    Math.toDegrees(roll), Math.toDegrees(pitch), Math.toDegrees(yaw));
        }
    }
}
