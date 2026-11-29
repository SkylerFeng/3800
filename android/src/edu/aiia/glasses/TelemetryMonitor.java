package edu.aiia.glasses;

import android.media.AudioManager;
import android.media.ToneGenerator;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.widget.TextView;
import java.io.BufferedInputStream;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.Proxy;
import java.net.Socket;

final class TelemetryMonitor {
    private static final int TONE_MS = 80;
    private final Handler ui = new Handler(Looper.getMainLooper());
    private final TextView status;
    private final Runnable tick = this::refresh;
    private Link link;
    private ToneGenerator sound;
    private boolean soundEnabled;
    private int lastCadence;
    private long nextTone;

    TelemetryMonitor(TextView status) {
        this.status = status;
    }

    void start(String address, int port, boolean playSound) {
        stop();
        final String host;
        try {
            host = Relay.eyeAddress(address).getHost();
        } catch (IOException error) {
            status.setText(error.getMessage());
            return;
        }
        if (port < 1 || port > 65535) {
            status.setText("遥测端口应在 1 至 65535 之间。");
            return;
        }
        soundEnabled = playSound;
        if (playSound) {
            try {
                sound = new ToneGenerator(AudioManager.STREAM_MUSIC, 70);
            } catch (RuntimeException error) {
                sound = null;
            }
        }
        link = new Link(host, port);
        new Thread(link, "3800-telemetry").start();
        refresh();
    }

    void stop() {
        ui.removeCallbacks(tick);
        if (link != null) {
            link.close();
            link = null;
        }
        if (sound != null) {
            sound.release();
            sound = null;
        }
        lastCadence = 0;
        status.setText("眼镜遥测已停止");
    }

    private void refresh() {
        Link active = link;
        if (active == null) return;
        String detail;
        int cadence;
        long now = SystemClock.elapsedRealtime();
        synchronized (active) {
            detail = active.state + "\n声纳  " + active.samples.sonar(now)
                    + "\nIMU  " + active.samples.imu(now);
            cadence = sound == null ? 0 : active.samples.cadence(now);
        }
        if (soundEnabled && sound == null) detail += "\n本机提示音不可用";
        if (!detail.contentEquals(status.getText())) status.setText(detail);
        if (cadence != lastCadence) {
            if (sound != null) sound.stopTone();
            lastCadence = cadence;
            nextTone = now;
        }
        if (cadence > 0 && now >= nextTone) {
            sound.startTone(ToneGenerator.TONE_PROP_BEEP, TONE_MS);
            nextTone = now + cadence;
        }
        long delay = cadence > 0 ? Math.max(1, Math.min(50, nextTone - now)) : 50;
        ui.postDelayed(tick, delay);
    }

    private static final class Link implements Runnable {
        private final String host;
        private final int port;
        private volatile boolean stopped;
        private Socket socket;
        private TelemetryWire.Samples samples = new TelemetryWire.Samples();
        private String state = "正在连接眼镜遥测";

        Link(String host, int port) {
            this.host = host;
            this.port = port;
        }

        synchronized void close() {
            stopped = true;
            closeSocket();
        }

        private void closeSocket() {
            if (socket == null) return;
            try {
                socket.close();
            } catch (IOException ignored) {
                // Shutting down a disconnected socket.
            }
            socket = null;
        }

        @Override public void run() {
            while (!stopped) {
                try (Socket connection = new Socket(Proxy.NO_PROXY)) {
                    synchronized (this) {
                        if (stopped) return;
                        socket = connection;
                        state = "正在连接眼镜遥测";
                    }
                    connection.connect(new InetSocketAddress(host, port), 2500);
                    connection.setSoTimeout(2000);
                    BufferedInputStream input = new BufferedInputStream(connection.getInputStream());
                    TelemetryWire.Samples current = new TelemetryWire.Samples();
                    while (!stopped) {
                        // Read the network outside the lock so a stalled socket cannot block the UI.
                        TelemetryWire.read(input, current, SystemClock::elapsedRealtime);
                        synchronized (this) {
                            samples.copyFrom(current);
                            state = "眼镜遥测已连接";
                        }
                    }
                } catch (IOException error) {
                    synchronized (this) {
                        samples = new TelemetryWire.Samples();
                        state = "遥测连接中断，正在重连";
                    }
                } finally {
                    synchronized (this) { closeSocket(); }
                }
                for (int interval = 0; interval < 8 && !stopped; interval++) {
                    SystemClock.sleep(125);
                }
            }
        }
    }
}
