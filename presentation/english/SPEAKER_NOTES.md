# Speaker script and timing

Main talk: 460 seconds plus a 20-second transition buffer. Q&A: 120 seconds. Names and three demo videos still need to be inserted. Each demo budget includes 25 seconds of video and ten seconds of explanation.

The script is in English; the implemented assistant and recordings may still use Mandarin. Translating the slides does not change the software language.

## Slide 1 · Assistive Smart Glasses

00:00–00:10

Hello, I am [name]. We built assistive smart glasses that combine scene questions, local obstacle cues and map navigation.

**Presenter notes:** Speaker A: introduce yourself by name at your first speaking turn. Replace member names before presenting.

## Slide 2 · From visual information to practical assistance

00:10–00:40

Our course prototype addresses three everyday tasks: asking about the scene, noticing nearby obstacles, and choosing a destination. We combine these through one voice-led interface to reduce screen interaction. The user still controls destination selection and route departure. These needs come from the project scope; we have not yet validated them through a formal study with blind users.

**Presenter notes:** Needs are based on the course project scope; no formal interviews with blind users have been conducted. Link the three tasks to the three demos.

## Slide 3 · Design influences from wearable and audio systems

00:40–01:05

Three open-source projects informed our design. Omi illustrates collaboration between a wearable and a phone. OpenSQZ Glass suggests separating sensing from model computation. Soundscape highlights audio interaction with the environment. We adapt these ideas to our own hardware and task flow; we do not inherit their performance claims or present their results as ours.

**Presenter notes:** Discuss design influences, not reproduced performance. These projects are references, not evidence for this prototype’s accuracy.

## Slide 4 · A distributed system with clear responsibilities

01:05–01:50

I am [name], and I will explain the system. The glasses capture images and sensor data. The Android phone receives them over its hotspot, handles recording, location and playback, and generates local distance beeps. A reachable computer runs speech recognition, session orchestration and speech synthesis. Online services provide Qwen vision and chat, plus Amap place search and routes. Images are sent as snapshots for questions. Telemetry currently stays on the phone. Remote questions require a usable phone-to-computer connection; campus network isolation can interrupt that path.

**Presenter notes:** Speaker B: first introduce yourself by name. Glasses use the phone hotspot. The phone also needs a reachable path to the PC; simultaneous connectivity depends on the handset and network. Telemetry remains local.

## Slide 5 · Hardware interfaces connect sensing to software

01:50–02:30

The hardware and software connect through documented interfaces. The camera exposes an HTTP MJPEG stream. The IMU and A22 sonar use separate UARTs, and telemetry travels over the XIAO v3 TCP protocol with CRC checking. The board also supports PCM microphone recording and motor commands with acknowledgements. Our current assistant normally records through the phone. An acknowledgement is protocol evidence, not proof that the motor physically vibrated. Image size is read from each received frame rather than assumed.

**Presenter notes:** The hardware teammate implements acquisition and firmware. The software parses the documented fields. Board recording is available as an interface; routine assistant input uses the phone microphone. Motor motion still needs physical verification.

## Slide 6 · The Agent coordinates tools and session state

02:30–03:15

Here, Agent means intent routing plus session state, rather than a model freely controlling every tool. Voice transcription or text enters the same interface. Rules select vision, maps, device status or chat, while session state retains candidate places, a route, recent target names and recent chat. For example, after asking about a cup’s color, “Where is it?” can reuse the target name and invoke vision again. This is contextual reference resolution, not continuous object tracking. Timeouts and readable errors help preserve the interaction when a service fails.

**Presenter notes:** The Agent uses local intent rules and bounded session state, not unrestricted LLM tool use. Up to eight visual target names and six chat rounds are retained. Confirm changes of destination and departure.

## Slide 7 · Demo A · Visual Q&A and a follow-up question

03:15–03:50

I am [name]. This clip shows a scene question followed by a reference to the same target. Check the displayed input image alongside the answer.

**Presenter notes:** Speaker C: introduce yourself by name. Play about 25 seconds, then explain for ten seconds. Use only claims actually demonstrated in the recording. No clip is embedded yet.

## Slide 8 · Three distance bands trigger local phone beeps

03:50–04:25

Obstacle cues use deterministic rules on the phone, independent of the language model. Up to thirty centimeters produces a beep every two hundred milliseconds. Thirty to fifty uses four hundred and fifty, and fifty to eighty uses eight hundred and fifty. Invalid, missing or stale measurements remain explicit states instead of reusing an old distance. These thresholds need user evaluation. Silence beyond the alert range does not establish a safe path, and current telemetry requires the app to stay in the foreground.

**Presenter notes:** Thresholds are configurable engineering choices, not validated safety distances. Beyond 80 cm, silence does not mean the path is safe. The app must remain in the foreground; opening independent Amap pauses telemetry.

## Slide 9 · Demo B · Distance bands and orientation feedback

04:25–05:00

Listen for the beep rate changing with distance. The display also exposes sensor state and orientation. These are local measurements, not a model’s safety judgement.

**Presenter notes:** Play approximately 25 seconds with the original audio. Explain only what the video contains. If the recording has no IMU motion, emphasize sonar instead. Video remains a placeholder.

## Slide 10 · Navigation combines map search and user choice

05:00–05:35

I am [name]. Navigation starts from a spoken or typed destination. The assistant searches map candidates, reads the name and address, and preserves the selection until departure is confirmed. It can use Amap route steps inside our interface or hand the endpoint to the Amap app. The map provides the route; the language model does not invent turns. Stale location stops specific guidance. After independent Amap navigation, the user must return to our app manually.

**Presenter notes:** Speaker D: introduce yourself by name. For three members, use the agreed allocation. Repeat the actual place name and address. Amap handles its own navigation audio. There is no automatic completion callback; the user returns manually.

## Slide 11 · Demo C · From a spoken place to map navigation

05:35–06:10

This clip follows destination search, address verification and departure. If Amap opens, its app takes over route guidance. Returning to our assistant remains a manual action.

**Presenter notes:** Play about 25 seconds and explain for ten seconds. If the clip opens Amap, identify the app handoff explicitly. Redact personal notifications, accounts and precise private locations. Video is not embedded.

## Slide 12 · Separate software tests from device evidence

06:10–06:55

We separate three forms of evidence. Unit and API tests check thresholds, invalid inputs, timeouts and session behavior. Protocol and simulator checks examine framing, CRC handling, reconnection and interface behavior. Historical device records show camera, sonar and IMU reception in the tested setup. The software run recorded one hundred and forty-one passing Python tests, plus Java protocol checks. These verify implementation behavior, not recognition accuracy. The next evaluation should measure question-answer correctness, median and tail latency, and how often tasks need recovery.

**Presenter notes:** The 141 Python tests were rerun on 29 November 2026 in the preceding presentation work. Java protocol checks passed. Historical hardware reception was recorded on 22 November 2026; it does not establish current connectivity. No new hardware test was performed for translation.

## Slide 13 · A working prototype, with evaluation still ahead

06:55–07:40

Our main result is an integrated demonstrable prototype: image snapshots feed visual questions and map tools, while distance and orientation produce local phone feedback. The separation lets local cues avoid waiting for cloud inference, and session state supports follow-up requests. However, the current app pauses telemetry in the background, and remote questions depend on network reachability. Physical motor response and long-term stability still need evaluation. We have no systematic recognition-accuracy or field-safety results, and no formal user study yet. Thank you; we welcome your questions.

**Presenter notes:** Do not present 141 tests as an accuracy score. Historical camera/IMU/sonar reception and software evidence have different scopes. The motor, background operation and user evaluation remain open. End the main talk and begin the two-minute Q&A.

## Slide 14 · Key parameters and current limitations

Q&A backup; outside the main talk

*Use this slide only when relevant to a question.*

**Presenter notes:** Backup only. Firmware config specifies VGA; historical received frames may differ, so inspect actual dimensions. The IMU does not replace GPS. Local telemetry is not forwarded to the desktop Agent.

## Slide 15 · Speaking roles and the eight-minute schedule

Q&A backup; outside the main talk

*Use this slide only when relevant to a question.*

**Presenter notes:** Names and team size are unknown. Every member must speak and first introduce themselves. The four-member split follows page order; the three-member split requires rehearsed handovers. Replace role letters with actual names.

## Slide 16 · Project repositories and supporting references

Q&A backup; outside the main talk

*Use this slide only when relevant to a question.*

**Presenter notes:** Hardware uses the fixed commit shown; software evidence includes local unpushed changes. Related projects are design references, not sources for measured results. The latest course requirement is eight minutes plus two minutes Q&A.
