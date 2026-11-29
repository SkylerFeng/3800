package edu.aiia.glasses;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.util.zip.CRC32;

public final class TelemetryWireTest {
    private static byte[] frame(int type, byte[] payload) {
        CRC32 crc = new CRC32();
        crc.update(payload);
        return ByteBuffer.allocate(28 + payload.length).order(ByteOrder.LITTLE_ENDIAN)
                .putInt(0x4f414958).put((byte) 3).put((byte) type).putShort((short) 0)
                .putInt(0).putLong(0).putInt(payload.length).putInt((int) crc.getValue())
                .put(payload).array();
    }

    private static byte[] sonar(int distance, int status) {
        return frame(0x11, ByteBuffer.allocate(8).order(ByteOrder.LITTLE_ENDIAN)
                .putShort((short) distance).putShort((short) distance).put((byte) status)
                .put((byte) 0).putShort((short) 0).array());
    }

    private static void read(byte[] frame, TelemetryWire.Samples samples) throws IOException {
        TelemetryWire.read(new ByteArrayInputStream(frame) {
            @Override public synchronized int read(byte[] data, int offset, int size) {
                return super.read(data, offset, Math.min(3, size));
            }
        }, samples, () -> 100);
    }

    public static void main(String[] args) throws IOException {
        TelemetryWire.Samples samples = new TelemetryWire.Samples();
        int[] distances = {300, 301, 500, 501, 800, 801};
        int[] cadences = {200, 450, 450, 850, 850, 0};
        for (int i = 0; i < distances.length; i++) {
            read(sonar(distances[i], 1), samples);
            assert samples.cadence(100) == cadences[i];
        }
        read(sonar(200, 1), samples);
        assert samples.cadence(3100) == 0 && samples.sonar(3100).equals("数据过期");
        read(sonar(65535, 2), samples);
        assert samples.cadence(100) == 0 && samples.sonar(100).equals("无有效回波");
        byte[] imu = ByteBuffer.allocate(28).order(ByteOrder.LITTLE_ENDIAN)
                .putFloat(1).putFloat(0).putFloat(0).putFloat(0)
                .putFloat((float) Math.PI / 2).putFloat(0).putFloat(0).array();
        read(frame(0x10, imu), samples);
        assert samples.imu(100).contains("横滚 90°");
        assert samples.imu(2100).equals("数据过期");
        byte[] bad = sonar(300, 1);
        bad[bad.length - 1] ^= 1;
        try {
            read(bad, samples);
            throw new AssertionError("CRC corruption was accepted");
        } catch (IOException expected) {
            assert expected.getMessage().contains("校验");
        }
        System.out.println("PASS: XIAO v3 split frames, CRC, IMU, three bands and stale data");
    }
}
