"""Comprehensive History notes for UPSC Prelims."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    diagram,
    h,
    learn_more,
    note,
    p,
    revise,
    story,
    table,
    timeline,
    trick,
)

HISTORY_NOTES = {
    "Ancient India": note(
        "Ancient India — Stone Age to Guptas",
        "A civilisational arc: Harappan cities, Vedic worlds, heterodox faiths, Magadha empires, and classical florescence.",
        22,
        [
            story(
                "Walk from a Harappan drain to an Ashokan edict to a Gupta temple doorway — each is a different answer to the same question: how do people organise life, belief, and power?"
            ),
            h("Indus Valley / Harappan Civilisation"),
            bullets(
                [
                    "Bronze Age urban culture (mature phase ~2600–1900 BCE).",
                    "Planned cities: citadel + lower town; baked brick; drainage; weights & measures.",
                    "Sites: Harappa, Mohenjo-daro (Great Bath), Lothal (dockyard evidence), Dholavira (water systems), Kalibangan, Rakhigarhi.",
                    "Economy: agriculture, craft (beads), trade (Mesopotamia links debated/supported by finds).",
                    "Script undeciphered; horse evidence scarce; iron absent (Bronze Age).",
                    "Decline: climate, river shifts, multiple factors — avoid single-cause absolute answers.",
                ]
            ),
            trick("IVC = Bronze, planned, undeciphered", "Iron & large horse culture ≠ mature Harappan standard list."),
            h("Vedic age"),
            table(
                ["Phase", "Features"],
                [
                    ["Early Vedic (Rigvedic)", "Pastoral; tribe (jana); Indra/Agni; sabha/samiti; less rigid varna"],
                    ["Later Vedic", "Agriculture + iron; janapadas; ritual elaboration; varna solidifies; Painted Grey Ware contexts"],
                ],
            ),
            h("Heterodox movements & Mahajanapadas"),
            bullets(
                [
                    "6th century BCE: Buddhism (Four Noble Truths, Eightfold Path), Jainism (Triratna, ahimsa).",
                    "Sixteen Mahajanapadas; Magadha rises (Bimbisara, Ajatashatru) — iron, rivers, elephants, ambition.",
                    "Persian & Greek contacts; Alexander 326 BCE; political vacuum aids Mauryas.",
                ]
            ),
            timeline(
                [
                    ("c. 321 BCE", "Chandragupta Maurya — Arthashastra tradition (Kautilya)"),
                    ("268–232 BCE", "Ashoka — Kalinga, Dhamma, edicts (Brahmi/Kharosthi)"),
                    ("c. 185 BCE", "Mauryan decline; Sungas etc."),
                    ("c. 1st–3rd C CE", "Kushanas — Kanishka; Silk Route; Gandhara art"),
                    ("c. 4th–6th C CE", "Gupta age — classical literature, science, temple beginnings"),
                ]
            ),
            h("Mauryan state & Ashoka"),
            bullets(
                [
                    "Centralised empire; espionage; highways; Pataliputra.",
                    "Ashokan Dhamma: ethical governance — not merely 'convert all to Buddhism' as a cartoon.",
                    "Major/Minor Rock & Pillar Edicts; welfare measures; Buddhist missions.",
                ]
            ),
            h("Gupta age highlights"),
            bullets(
                [
                    "Samudragupta — Prayaga Prashasti (Harisena).",
                    "Land grants; agrarian expansion; classical Sanskrit (Kalidasa).",
                    "Aryabhata, metallurgy (Iron Pillar tradition), temple architecture beginnings.",
                    "'Golden Age' label = cultural-scientific flowering — not absence of social hierarchy.",
                ]
            ),
            learn_more(
                "Sangam & South India snapshot",
                "Extra only if your weak area is ancient South.",
                [
                    p("Sangam literature (Tamil) — chieftains, trade, poetry. Satavahanas in Deccan bridge north-south. Cholas appear later as imperial power in early medieval frame."),
                ],
            ),
            *revise(
                [
                    "Harappan urban traits + key sites",
                    "Early vs Later Vedic",
                    "Ashoka Dhamma & edicts; Gupta cultural markers",
                ]
            ),
        ],
    ),
    "Medieval India": note(
        "Medieval India — Sultanate, Regional Kingdoms, Mughals",
        "Delhi Sultanate experiments, Vijayanagara, Bhakti–Sufi worlds, and Mughal administration.",
        20,
        [
            story(
                "Medieval India is not one empire's monologue — it is a conversation among Sultanate capitals, Deccan courts, temple cities, Sufi hospices, and Bhakti poets."
            ),
            h("Delhi Sultanate (1206–1526)"),
            table(
                ["Dynasty", "Anchor facts"],
                [
                    ["Mamluk/Slave", "Qutbuddin Aibak; Iltutmish (tanka/jital; nominee Razia); Balban (kingship theory)"],
                    ["Khilji", "Alauddin — market control, standing army, expansion"],
                    ["Tughlaq", "Muhammad bin Tughlaq experiments (token currency, capital shift); Firoz Shah public works"],
                    ["Sayyid & Lodhi", "Decline; Ibrahim Lodhi defeated by Babur (1526)"],
                ],
            ),
            trick("Iqta", "Revenue/military assignment under Sultanate → later echoes in jagir debates."),
            h("Regional powers & culture"),
            bullets(
                [
                    "Vijayanagara (Harihara–Bukka, 1336) — Krishna Deva Raya; conflict with Bahmani/Deccan Sultanates; Talikota 1565.",
                    "Bahmani & successor Deccan sultanates; Indo-Islamic architecture (domes, arches, minars).",
                    "Bhakti: nirguna (Kabir, Nanak) & saguna streams; vernacular devotion.",
                    "Sufi silsilas (Chishti, Suhrawardi etc.) — khanqahs, syncretic social spaces.",
                ]
            ),
            h("Mughal Empire — political spine"),
            timeline(
                [
                    ("1526", "Babur — First Panipat; gunpowder polity"),
                    ("1556–1605", "Akbar — mansabdari, sulh-i-kul, expansion"),
                    ("1628–58", "Shah Jahan — peak architecture (Taj)"),
                    ("1658–1707", "Aurangzeb — Deccan focus; jizya debates; overextension"),
                    ("18th C", "Succession states; jagirdari stress; regional powers"),
                ]
            ),
            h("Mughal administration (Prelims core)"),
            bullets(
                [
                    "Mansabdari: zat (personal rank) & sawar (cavalry rank).",
                    "Land revenue: zabt/dahsala traditions (Todar Mal associated).",
                    "Jagirdari: salary via land assignments — crisis when jagirs scarce.",
                    "Provincial officers: subahdar, faujdar, amil — standard textbook set.",
                ]
            ),
            callout("Din-i-Ilahi was not a mass religion; treat it as Akbar's syncretic experiment among elites.", "info"),
            *revise(
                [
                    "Sultanate dynasty table + Alauddin markets",
                    "Vijayanagara & Talikota",
                    "Mansab zat/sawar; Akbar policy keywords",
                ]
            ),
        ],
    ),
    "Modern India": note(
        "Modern India — Conquest, Resistance, Freedom",
        "From Plassey to Partition: colonial structure, 1857, Congress politics, Gandhian mass struggle, and independence.",
        24,
        [
            story(
                "Modern Indian history is a relay race: merchants become rulers, peasants revolt, lawyers become agitators, and a spinning wheel becomes a national argument."
            ),
            h("Colonial expansion (anchors)"),
            timeline(
                [
                    ("1757", "Plassey — political foothold in Bengal"),
                    ("1764", "Buxar — diwani pathway"),
                    ("1793", "Permanent Settlement (Bengal)"),
                    ("1818/etc.", "Subsidiary alliances & annexations widen map"),
                    ("1857", "Great Revolt — end of Company (1858 Crown)"),
                ]
            ),
            h("1857 — causes & nature"),
            bullets(
                [
                    "Immediate: greased cartridges; deeper: land, faith, annexation (Doctrine of Lapse), sepoys' service conditions.",
                    "Centres: Meerut, Delhi, Kanpur, Lucknow, Jhansi.",
                    "Debate: first war of independence vs sepoy mutiny — UPSC prefers multi-causal analysis.",
                ]
            ),
            h("Nationalism — organisational phase"),
            bullets(
                [
                    "1885 INC (A.O. Hume organisational role; W.C. Bonnerjee first President).",
                    "Moderates vs Extremists; Surat Split 1907; Lucknow Pact 1916.",
                    "1905 Partition of Bengal → Swadeshi; 1909 separate electorates; 1919 Jallianwala; Rowlatt.",
                    "Revolutionary nationalism (Bengal, Punjab, HSRA) parallel to mass politics.",
                ]
            ),
            h("Gandhian mass movements"),
            table(
                ["Movement", "Trigger / end hooks"],
                [
                    ["Non-Cooperation (1920–22)", "Khilafat + Punjab wrongs; withdrawn after Chauri Chaura"],
                    ["Civil Disobedience (1930–34)", "Dandi Salt March; Gandhi–Irwin; Round Tables"],
                    ["Quit India (1942)", "Do or Die; underground phase; brutal repression"],
                ],
            ),
            trick("Lahore 1929", "Poorna Swaraj resolution; 26 Jan Independence Day pledge — later Republic Day echo."),
            h("Constitutional reforms under Crown"),
            table(
                ["Act", "Takeaway"],
                [
                    ["1909", "Separate electorates"],
                    ["1919", "Dyarchy in provinces"],
                    ["1935", "Provincial autonomy; federal scheme proposed"],
                    ["1947 Independence Act", "Two dominions; end of British paramountcy pathway"],
                ],
            ),
            learn_more(
                "Towards transfer of power",
                "Extra depth for Cabinet Mission / Mountbatten cluster.",
                [
                    bullets(
                        [
                            "Cripps Mission 1942 failed.",
                            "Cabinet Mission 1946 — Assembly path.",
                            "Direct Action; Partition violence; Mountbatten Plan; 15 Aug 1947.",
                        ]
                    )
                ],
            ),
            *revise(
                [
                    "Plassey–Buxar–1857–1885–1905–1919–1930–1942–1947",
                    "Movement table with Chauri Chaura & Dandi",
                    "1909/1919/1935 Act one-liners",
                ]
            ),
        ],
    ),
    "Art and Culture": note(
        "Art & Culture — Forms that Carried Civilisation",
        "Architecture, painting, classical dance/music, literature, and philosophy — mapped the way Prelims asks them.",
        18,
        [
            story(
                "Culture questions are geography in costume: a shikhara points north, a gopuram shouts south, a miniature whispers a court, a raga remembers a season."
            ),
            h("Temple architecture"),
            table(
                ["Style", "Markers"],
                [
                    ["Nagara", "North; curvilinear shikhara; latina etc."],
                    ["Dravida", "South; vimana; gopuram gateways"],
                    ["Vesara", "Hybrid Deccan experiments (e.g., Hoysala ornate)"],
                ],
            ),
            h("Buddhist & rock-cut"),
            bullets(
                [
                    "Stupa (relics), chaitya (prayer hall), vihara (monastery).",
                    "Ajanta paintings; Ellora (Buddhist–Hindu–Jain); Sanchi.",
                ]
            ),
            h("Indo-Islamic & Mughal"),
            bullets(
                [
                    "Arch, dome, minaret, calligraphy; Qutb complex; Fatehpur Sikri; Taj Mahal.",
                    "Painting: Mughal miniatures; Rajput/Pahari schools; Deccani styles.",
                ]
            ),
            h("Classical dance (state links)"),
            table(
                ["Dance", "Homeland cue"],
                [
                    ["Bharatanatyam", "Tamil Nadu"],
                    ["Kathak", "North India"],
                    ["Kathakali", "Kerala"],
                    ["Odissi", "Odisha"],
                    ["Kuchipudi", "Andhra"],
                    ["Manipuri", "Manipur"],
                    ["Sattriya", "Assam"],
                    ["Mohiniyattam", "Kerala"],
                ],
            ),
            trick("BTO KMK MS", "Make your own mnemonic for 8 classical dances — pair each with state."),
            h("Painting & crafts (frequent pairs)"),
            bullets(
                [
                    "Madhubani — Bihar; Warli — Maharashtra; Pattachitra — Odisha/Bengal; Kalamkari — Andhra.",
                    "UNESCO ICH examples: Yoga, Vedic chanting, Kumbh themes, etc. (verify latest list when revising CA).",
                ]
            ),
            *revise(
                [
                    "Nagara/Dravida/Vesara",
                    "Stupa–chaitya–vihara; Ajanta/Ellora",
                    "Classical dance–state table",
                ]
            ),
        ],
    ),
    "World History": note(
        "World History — Revolutions & Global Order",
        "Selective world history for Prelims: revolutions, industrialisation, world wars, decolonisation, Cold War.",
        14,
        [
            story(
                "UPSC does not ask you to memorise all continents' kings — it asks for hinge moments that remade politics: rights, industry, empire, and ideology."
            ),
            h("Atlantic revolutions"),
            bullets(
                [
                    "American Revolution → 1776 Declaration; constitutionalism; liberty vs slavery contradiction.",
                    "French Revolution 1789 — liberty, equality, fraternity; end of ancien régime; Napoleonic aftermath.",
                    "Ideas: Enlightenment, social contract, nationalism.",
                ]
            ),
            h("Industrial Revolution & empire"),
            bullets(
                [
                    "Began in Britain — coal, cotton, steam, capital, empire markets.",
                    "Social effects: urbanisation, working class, socialism/Marxism responses.",
                    "Imperial scramble; opium/trade empires; colonial drain debates linked to Indian modern history.",
                ]
            ),
            timeline(
                [
                    ("1914–18", "World War I; League of Nations"),
                    ("1917", "Russian Revolution — socialist state"),
                    ("1929", "Great Depression"),
                    ("1939–45", "World War II; UN 1945"),
                    ("1947+", "Decolonisation wave"),
                    ("1947–91", "Cold War bipolarity — NAM space for India"),
                ]
            ),
            trick("1789 / 1776 / 1917", "France / America / Russia — three revolutions, three vocabularies of modernity."),
            callout("For India papers, always link world events to Indian nationalism, economy, or institutions when possible.", "info"),
            *revise(
                [
                    "1776, 1789, Industrial Revolution Britain",
                    "WWI → League; WWII → UN",
                    "Cold War & decolonisation outline",
                ]
            ),
        ],
    ),
}
