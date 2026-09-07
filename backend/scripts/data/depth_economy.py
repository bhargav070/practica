"""Deep-dive supplements for Economy."""

from __future__ import annotations

from data.notes_lib import bullets, callout, h, learn_more, p, table, trick

ECONOMY_DEPTH: dict[str, list[dict]] = {
    "National Income": [
        h("GVA to GDP bridge (modern data language)"),
        bullets(
            [
                "GVA at basic prices + product taxes − product subsidies = GDP.",
                "Sectoral shares: primary/secondary/tertiary — structural transformation story.",
                "Limitations of GDP: unpaid care work, environment, inequality, informal economy measurement issues.",
            ]
        ),
        learn_more(
            "Base year & revision",
            "Why numbers jump in news.",
            [
                p("When base year changes, growth series are rebased. Compare like with like; don't panic at one headline print without context."),
            ],
        ),
        trick("Per capita = National income / population", "Welfare proxy, not destiny."),
    ],
    "Banking and Finance": [
        h("NPA & banking health vocabulary"),
        table(
            ["Term", "Meaning"],
            [
                ["Gross NPA", "Stressed advances before provisions"],
                ["Net NPA", "After provisions"],
                ["PCA", "RBI supervisory constraints on weak banks"],
                ["Prompt Corrective", "Capital/asset/profit triggers"],
                ["Basel norms", "Capital adequacy frameworks"],
            ],
        ),
        learn_more(
            "Monetary vs fiscal — who does what",
            "Confusion killer.",
            [
                bullets(
                    [
                        "RBI/MPC: policy rate, liquidity, inflation target.",
                        "Government: taxes, spending, deficits, GST.",
                        "Coordination needed; institutional separation matters for credibility.",
                    ]
                )
            ],
        ),
        callout("Payments banks: cannot lend like universal banks generally; take deposits with limits — differentiated licence.", "info"),
    ],
    "Fiscal Policy": [
        h("Tax concepts"),
        bullets(
            [
                "Direct vs indirect; progressive vs regressive intuition.",
                "GST: CGST+SGST on intra-state; IGST on inter-state.",
                "Tax expenditure (incentives) vs capital expenditure — Budget reading skill.",
                "Off-budget borrowings debates — transparency theme.",
            ]
        ),
        learn_more(
            "Finance Commission vs GST Council vs Budget",
            "Roles.",
            [
                table(
                    ["Body/doc", "Does"],
                    [
                        ["Finance Commission", "Recommends vertical/horizontal devolution"],
                        ["GST Council", "GST design/rates/exemptions decisions"],
                        ["Union Budget", "Annual receipts/expenditure plan of Union"],
                    ],
                )
            ],
        ),
        trick("Primary deficit ignores interest — shows current borrowing hunger excluding past debt service.", "Fiscal deficit includes interest."),
    ],
    "Monetary Policy": [
        h("Inflation types & causes"),
        bullets(
            [
                "Demand-pull: too much money chasing goods.",
                "Cost-push: supply shocks (oil, food).",
                "Built-in / expectations-driven inflation.",
                "Deflation vs disinflation (fall in prices vs fall in inflation rate).",
            ]
        ),
        learn_more(
            "Transmission channels",
            "Why repo cuts may not instantly boost credit.",
            [
                p("Banks' liability costs, risk appetite, NPAs, liquidity overhang, and credit demand all affect transmission. Prelims wants directionality more than econometrics."),
            ],
        ),
    ],
    "External Sector": [
        h("BoP identity intuition"),
        bullets(
            [
                "Current account + capital account + errors/omissions + reserve changes ≈ balance.",
                "CAD financed by capital inflows / reserve drawdown.",
                "Remittances cushion India's CAD historically.",
            ]
        ),
        learn_more(
            "Exchange rate regimes",
            "Vocabulary.",
            [
                table(
                    ["Regime", "Idea"],
                    [
                        ["Fixed/peg", "Central bank defends rate"],
                        ["Floating", "Market determined"],
                        ["Managed float", "India-like intervention"],
                    ],
                )
            ],
        ),
        callout("Convertibility: current account yes; capital account managed — classic Prelims line.", "warning"),
    ],
}
