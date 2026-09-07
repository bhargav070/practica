"""SSC CGL Paper 2 — Computer Knowledge study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    note,
    revise,
    steps,
    story,
    table,
    trick,
)

PAPER2_COMPUTER_NOTES = {
    "Computer Basics & Generations": note(
        "Computer Basics & Generations — Foundations",
        "What a computer is, IPOS cycle, generations, and number systems for SSC.",
        15,
        [
            story(
                "SSC Computer Awareness starts with definitions and generations. "
                "Know the technology jump each generation made — vacuum tubes to AI-era computing cues."
            ),
            h("Computer fundamentals"),
            bullets(
                [
                    "Computer: electronic device that accepts data (input), processes it, stores, and outputs information.",
                    "IPOS cycle: Input → Process → Output → Storage.",
                    "Characteristics: speed, accuracy, diligence, versatility, storage — and no self IQ (program-bound).",
                    "Data vs information: raw facts vs processed, meaningful output.",
                    "Hardware vs software vs firmware basics.",
                ]
            ),
            h("Generations of computers"),
            table(
                ["Generation", "Key technology", "Cue"],
                [
                    ["1st", "Vacuum tubes", "ENIAC-era; bulky; machine language"],
                    ["2nd", "Transistors", "Smaller, cooler; assembly language rise"],
                    ["3rd", "Integrated Circuits (ICs)", "Minicomputers; OS growth"],
                    ["4th", "Microprocessors", "PCs; GUIs; networking boom"],
                    ["5th", "AI / ULSI cues", "Parallel processing, intelligent systems (exam framing)"],
                ],
            ),
            h("Number systems (exam)"),
            bullets(
                [
                    "Binary (0,1), Octal (0–7), Decimal (0–9), Hexadecimal (0–9, A–F).",
                    "Bit, nibble (4 bits), byte (8 bits), KB/MB/GB/TB powers of 2 (1024) in classical SSC keys.",
                    "ASCII / Unicode as character encoding ideas.",
                ]
            ),
            trick(
                "Generation = switching device",
                "If asked 'second generation used…' answer Transistors — the switching tech is the standard SSC key.",
            ),
            *revise(
                [
                    "IPOS cycle & data vs information",
                    "Five generations table",
                    "Bit/byte and binary–hex idea",
                ]
            ),
        ],
    ),
    "Hardware & Software": note(
        "Hardware & Software — Devices & Programs",
        "CPU memory hierarchy, I/O devices, OS types, and software categories.",
        16,
        [
            story(
                "Hardware/software questions are matching-heavy: which memory is volatile, which device is both I/O, "
                "which software is system vs application. Keep crisp definitions."
            ),
            h("Hardware map"),
            table(
                ["Unit", "Role"],
                [
                    ["CPU (ALU + CU + registers)", "Process instructions"],
                    ["RAM", "Volatile primary memory"],
                    ["ROM", "Non-volatile firmware store"],
                    ["Cache", "High-speed memory near CPU"],
                    ["HDD/SSD", "Secondary storage"],
                    ["Input devices", "Keyboard, mouse, scanner, mic"],
                    ["Output devices", "Monitor, printer, speaker"],
                    ["I/O both", "Touchscreen, modem (contextual)"],
                ],
            ),
            h("Software categories"),
            bullets(
                [
                    "System software: OS, device drivers, utilities, language translators (compiler/interpreter/assembler).",
                    "Application software: Word processors, spreadsheets, browsers, media players.",
                    "OS functions: process, memory, file, device management; examples Windows, Linux, macOS, Android.",
                    "Compiler: whole program → machine code; Interpreter: line-by-line execution.",
                    "Open source vs proprietary one-liners.",
                ]
            ),
            steps(
                [
                    "Classify the asked item as hardware/software first.",
                    "If memory: volatile? primary/secondary? speed vs size tradeoff.",
                    "If software: system vs application vs utility.",
                    "Match ports/connectors only when specifically asked (USB, HDMI).",
                ],
                title="MCQ filter",
            ),
            trick(
                "Volatile memory",
                "RAM loses content without power; ROM does not. Cache is also volatile high-speed memory.",
            ),
            callout(
                "SSD has no spinning platter — faster access, shock resistant; HDD is magnetic platter based.",
                "info",
            ),
            *revise(
                [
                    "CPU parts; RAM vs ROM vs cache",
                    "System vs application software",
                    "Compiler vs interpreter",
                ]
            ),
        ],
    ),
    "MS Office": note(
        "MS Office — Word, Excel, PowerPoint Essentials",
        "Shortcuts, features, and exam-favourite Excel functions.",
        15,
        [
            story(
                "MS Office in SSC is shortcut + feature identification. "
                "Excel formulae and Word shortcut keys appear repeatedly — drill the high-frequency set."
            ),
            h("MS Word"),
            bullets(
                [
                    "Common shortcuts: Ctrl+C/X/V/Z/Y/A/S/P/B/I/U; Ctrl+Enter page break.",
                    "Mail Merge: main document + data source → personalized letters.",
                    "Views: Print Layout, Web Layout, Outline; Track Changes & comments.",
                    "Headers/footers, page numbers, styles, templates.",
                ]
            ),
            h("MS Excel"),
            table(
                ["Item", "Meaning"],
                [
                    ["Cell / range", "A1 ; A1:B5"],
                    ["=SUM(range)", "Adds values"],
                    ["=AVERAGE / MAX / MIN / COUNT", "Common stats"],
                    ["=IF(condition, t, f)", "Logical branching"],
                    ["Relative vs absolute", "A1 vs $A$1 when filling"],
                    ["Charts", "Column, bar, pie, line from selected data"],
                ],
            ),
            h("MS PowerPoint"),
            bullets(
                [
                    "Slides, layouts, themes, transitions vs animations distinction.",
                    "Slide Show shortcuts: F5 from start; Shift+F5 from current (common).",
                    "Handouts and notes pages ideas.",
                ]
            ),
            trick(
                "Absolute reference",
                "Use $ to lock cell refs when copying formulae — classic Excel SSC question.",
            ),
            *revise(
                [
                    "Word mail merge components",
                    "Excel SUM/IF and $ references",
                    "PowerPoint transition vs animation",
                ]
            ),
        ],
    ),
    "Networking & Internet": note(
        "Networking & Internet — Connectivity Basics",
        "LAN/WAN, topologies, protocols, IP, and web terminology.",
        16,
        [
            story(
                "Networking questions mix topology pictures with protocol full forms. "
                "Memorise HTTP/HTTPS, FTP, SMTP, TCP/IP roles and device functions (router vs switch)."
            ),
            h("Network types & devices"),
            table(
                ["Concept", "Cue"],
                [
                    ["LAN / MAN / WAN", "Campus / city / wide geographic"],
                    ["Topology", "Bus, star, ring, mesh — star most common in offices"],
                    ["NIC", "Network interface card"],
                    ["Switch", "Connects devices in LAN (data link level idea)"],
                    ["Router", "Connects networks; routes packets"],
                    ["Modem", "Modulate/demodulate for line access"],
                ],
            ),
            h("Internet & protocols"),
            bullets(
                [
                    "IP address identifies a device on a network; IPv4 vs IPv6 bit-length cue (32 vs 128).",
                    "DNS translates domain names to IP addresses.",
                    "HTTP web pages; HTTPS secured with TLS/SSL; FTP file transfer; SMTP email send; POP3/IMAP receive.",
                    "URL structure: protocol://domain/path",
                    "Browser vs search engine; email clients; cloud basics.",
                    "Bandwidth, broadband, Wi-Fi, Bluetooth short-range idea.",
                ]
            ),
            trick(
                "Full forms win marks",
                "HTML, URL, DNS, ISP, LAN, WAN, USB — keep an accurate full-form sheet; SSC loves them.",
            ),
            callout(
                "HTTPS is HTTP over an encrypted channel — encryption is the differentiator in options.",
                "info",
            ),
            *revise(
                [
                    "LAN/WAN; switch vs router",
                    "HTTP/HTTPS/FTP/SMTP/DNS roles",
                    "IPv4 32-bit vs IPv6 128-bit",
                ]
            ),
        ],
    ),
    "Cyber Security & Shortcuts": note(
        "Cyber Security & Shortcuts — Safety + Speed Keys",
        "Threats, safe practices, and high-yield keyboard shortcuts.",
        14,
        [
            story(
                "Cyber security in SSC is awareness-level: malware types, phishing, strong passwords, and 2FA idea. "
                "Couple that with a compact Windows/Office shortcut list for quick marks."
            ),
            h("Threats & defences"),
            table(
                ["Term", "Meaning"],
                [
                    ["Virus", "Malicious code attaching to files; needs host"],
                    ["Worm", "Self-replicating across networks"],
                    ["Trojan", "Malware disguised as useful software"],
                    ["Spyware / Adware", "Surveillance / aggressive ads"],
                    ["Ransomware", "Encrypts data for ransom"],
                    ["Phishing", "Fraudulent messages to steal credentials"],
                    ["Firewall", "Filters network traffic"],
                    ["Antivirus", "Detects/removes malware"],
                ],
            ),
            bullets(
                [
                    "Safe practices: strong unique passwords, software updates, avoid unknown links/USB, backup.",
                    "Authentication: something you know/have/are; 2FA adds a second factor.",
                    "HTTPS padlock cue; beware lookalike domains.",
                ]
            ),
            h("Shortcut pack (frequent)"),
            bullets(
                [
                    "Ctrl+Shift+Esc — Task Manager (Windows).",
                    "Alt+Tab — switch apps; Win+D — show desktop; Win+L — lock.",
                    "Ctrl+Shift+N — new folder (File Explorer).",
                    "Office: Ctrl+K hyperlink; Ctrl+F find; Ctrl+H replace.",
                ]
            ),
            trick(
                "Phishing vs spoofing language",
                "Phishing targets credentials via deceptive messages; know this definition against vague 'hacking' options.",
            ),
            *revise(
                [
                    "Malware type definitions",
                    "Phishing + firewall/antivirus roles",
                    "Windows & Office shortcut pack",
                ]
            ),
        ],
    ),
}
