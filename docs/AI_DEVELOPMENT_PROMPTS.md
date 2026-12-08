## 1. A Unified Voice Agent and Tool Routing

**User prompt — translated from the original Chinese**

> My idea is to use one Agent to manage the different functions. Whenever a function is needed, the Agent can analyze the voice input and call the appropriate function. This would make the system easier for visually impaired users to use: the Agent coordinates everything.

**AI response / implementation summary — not a verbatim quotation**

Voice transcripts and text were connected to the same conversational entry point. Local intent rules dispatch requests to vision, distance, device-status and map functions. Session state preserves destination candidates and route context, and the system can process multiple requests in sequence. The implementation uses rule-based routing and bounded state, rather than unrestricted LLM tool control.

**Team decision:** The user explicitly requested a unified voice interface, coordination across functions and reduced interaction effort.

**AI assistance:** Translating these requirements into interfaces, routing rules, session handling, implementation code and tests.

**Supporting records:** `app/assistant.py`, `app/assistant_intents.py`, and `docs/ARCHITECTURE.md`.

## 2. Mobile Deployment with a Phone Relay

**User prompt — translated from the original Chinese**

> The computer stays in the dormitory, while the phone and glasses need to move around campus. The computer cannot stay connected to the phone's hotspot. What can we do? Are there approaches in open-source projects that could help?

**User's subsequent selection — translated**

> Make the phone the data receiver for the glasses, while the dormitory computer performs computation remotely. I think this approach works; start implementing it.

**AI response / implementation summary — not a verbatim quotation**

The Android app retrieves snapshots from the glasses over the local MJPEG connection and relays questions and images to a reachable HTTPS backend. The computer runs ASR, the Agent, TTS and external API clients; the phone receives the response and audio. Subsequent work added phone-local IMU and sonar reception and proximity beeps. This local telemetry is not currently forwarded to the computer.

**Team decision:** The user identified the real mobility constraint and explicitly selected the phone-relay deployment.

**Attribution boundary:** Selecting an approach during an AI-assisted discussion does not establish that the team independently originated every part of that approach. The architectural discussion and implementation involved AI assistance.

**Supporting records:** `docs/ARCHITECTURE.md`, `docs/HARDWARE.md`, Android `Relay.java` and `TelemetryMonitor.java`, and `app/mobile.py`.

## 3. Follow-Up Questions and Object-Reference Memory

**User prompt excerpt — translated from the original Chinese**

> Remember the current task and recently seen objects. After the user asks, “What color is the cup?”, they can ask, “Where is it?” The Agent should understand that “it” refers to the cup and use a new image to determine its relative position.

**User's clarification — translated**

> For understanding “it,” I want the Agent we are building to retain a longer conversational context and coordinate the different modules.

**AI response / implementation summary — not a verbatim quotation**

Bounded target-name memory and reference resolution were implemented. A supported Mandarin reference such as “it” can be replaced with the most recent explicit target name before calling the vision tool again. Visual targets, map candidates and chat retain separate session state. The implementation keeps up to eight visual targets and six chat rounds, with a default fifteen-minute session. This is neither unlimited context nor continuous physical-object tracking.

**Team decision:** The user specified the follow-up scenario and requested Agent-managed context across modules.

**AI assistance:** Choosing implementable state structures, reference-resolution rules and regression tests. The exact memory limits were implementation choices, not parameters specified in the quoted prompt.

**Supporting records:** `docs/ARCHITECTURE.md` and the `visual_targets` and `answer_with_context` logic in `app/assistant.py`.

## 4. Inspecting the Image Submitted to the Vision Model

**User prompt — translated from the original Chinese**

> Can the LLM connect to the camera in real time? Sometimes, when I ask it to analyze the scene in front of me, it analyzes the previous image.

**User's proposed explanation — translated**

> I think the main reason might be that the LLM is not receiving the latest camera frame.

**User's requested change — translated**

> Yes, display the image being sent in the interface.

**AI response / implementation summary — not a verbatim quotation**

The assistant and debug interface were updated to show the JPEG submitted for the current visual question, together with its source and reception information. Each question is bound to an immutable snapshot, allowing the live preview to be compared with the actual inference input. Tests check that the displayed image matches the image passed to the vision provider.

**Team decision:** The user reported the observed problem, proposed a frame-selection hypothesis and requested visibility into the model input.

**Attribution boundary:** The proposed explanation was a hypothesis, not a proven sole cause. Displaying the submitted frame improves traceability; it does not establish zero-latency or continuous real-time vision.

**Supporting records:** `docs/ARCHITECTURE.md`, `app/assistant.py`, `app/service.py`, and the corresponding image endpoints.

## Suggested Development-Stage AI Disclosure

> The team specified the project goals, practical deployment constraints and interaction requirements, and directed iteration through feedback. Examples include requesting a unified voice Agent, selecting a phone-relay deployment for mobile use, defining object-reference follow-ups, and requesting inspection of the image submitted to the vision model. OpenAI Codex assisted with architectural alternatives, implementation, code generation, debugging, tests and documentation. These exchanges illustrate team direction and decision-making; they do not imply that all design details or source code were produced without AI assistance.

This paragraph covers development assistance only. These selected exchanges are not a complete record of every use of AI.

## Exact Conversation Evidence

If exact prompts and outputs are required, export the original messages or capture the corresponding exchanges with surrounding context. Label the prompts here as translations and replace response summaries only with verifiable original responses. Do not present reconstructed summaries as verbatim AI answers. Remove credentials from any exported material before sharing it.
