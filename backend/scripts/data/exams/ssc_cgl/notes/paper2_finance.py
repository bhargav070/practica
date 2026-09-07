"""SSC CGL Paper 2 — Finance & Economics study notes."""

from __future__ import annotations

from data.notes_lib import (
    bullets,
    callout,
    h,
    learn_more,
    note,
    p,
    revise,
    steps,
    story,
    table,
    timeline,
    trick,
)

PAPER2_FINANCE_NOTES = {
    "Fundamental Principles of Accounting": note(
        "Fundamental Principles of Accounting",
        "Accounting concepts, conventions, equation, and debit–credit rules.",
        17,
        [
            story(
                "Accounting is the language of business for SSC Finance papers. "
                "Master the accounting equation and golden rules of debit–credit — everything else builds on them."
            ),
            h("Accounting equation & cycle"),
            bullets(
                [
                    "Assets = Liabilities + Capital (Owner's equity).",
                    "Transactions affect at least two accounts (dual aspect).",
                    "Cycle: Journal → Ledger → Trial Balance → Adjustments → Final Accounts.",
                    "Capital introduced increases capital; drawings decrease capital.",
                ]
            ),
            h("Concepts & conventions"),
            table(
                ["Principle", "Meaning"],
                [
                    ["Going concern", "Business assumed to continue indefinitely"],
                    ["Accrual", "Recognise revenues/expenses when earned/incurred, not only cash"],
                    ["Consistency", "Same methods period to period"],
                    ["Prudence (conservatism)", "Anticipate losses, not profits"],
                    ["Materiality", "Significant items disclosed properly"],
                    ["Money measurement", "Record only monetary events"],
                    ["Historical cost", "Assets recorded at cost (basic)"],
                    ["Matching", "Expenses matched to related revenues"],
                ],
            ),
            h("Golden rules (personal/real/nominal)"),
            bullets(
                [
                    "Personal: Debit the receiver, Credit the giver.",
                    "Real: Debit what comes in, Credit what goes out.",
                    "Nominal: Debit expenses/losses, Credit incomes/gains.",
                    "Modern approach: debit increase in asset/expense; credit increase in liability/capital/income.",
                ]
            ),
            trick(
                "Trial balance equality",
                "Trial balance checks arithmetical accuracy of debit=credit totals — it does not prove absence of all errors (e.g., complete omission).",
            ),
            *revise(
                [
                    "Assets = Liabilities + Capital",
                    "Key concepts: accrual, prudence, going concern",
                    "Golden rules of debit–credit",
                ]
            ),
        ],
    ),
    "Financial Accounting": note(
        "Financial Accounting — Books & Final Accounts",
        "Journal entries, ledgers, depreciation, bills, and trading/P&L/balance sheet.",
        19,
        [
            story(
                "Financial accounting questions are procedural: which account is debited, how depreciation is charged, "
                "and how final accounts are arranged. Practise formats until they are automatic."
            ),
            h("Books of accounts"),
            bullets(
                [
                    "Journal: chronological debit–credit records with narration.",
                    "Ledger: account-wise classification; balancing accounts.",
                    "Subsidiary books: cash book, purchase/sales books, purchase/sales returns, journal proper.",
                    "Cash book may be single/double/triple column (cash/bank/discount).",
                    "Bank reconciliation statement: reconcile cash book bank balance with passbook.",
                ]
            ),
            h("Depreciation & key topics"),
            table(
                ["Topic", "SSC focus"],
                [
                    ["Straight line depreciation", "(Cost − Scrap)/Life ; equal annual charge"],
                    ["Written down value", "Rate % on reducing book value"],
                    ["Bills of exchange", "Drawer, drawee, payee; endorsement; discounting"],
                    ["Rectification", "Suspense account use for one-sided errors"],
                    ["Consignment / joint venture", "Basic distinction if in syllabus sets"],
                ],
            ),
            h("Final accounts"),
            steps(
                [
                    "Trading Account: gross profit = net sales − cost of goods sold.",
                    "Profit & Loss Account: net profit after operating/non-operating items.",
                    "Balance Sheet: assets and liabilities grouped; capital adjusted for net profit and drawings.",
                    "Adjustments: outstanding/prepaid, depreciation, bad debts, closing stock — adjust both sides carefully.",
                ],
                title="Year-end flow",
            ),
            callout(
                "Closing stock appears in Trading Account (credit) and Balance Sheet (asset) when adjusted from trial balance.",
                "info",
            ),
            trick(
                "Outstanding expense",
                "Add to expense in P&L and show as liability in Balance Sheet — double effect of accrual.",
            ),
            *revise(
                [
                    "Journal → ledger → TB → final accounts",
                    "SLM vs WDV depreciation",
                    "Adjustments for outstanding/prepaid/depreciation",
                ]
            ),
        ],
    ),
    "Basic Concepts of Economics": note(
        "Basic Concepts of Economics — Micro & Macro Starters",
        "Demand–supply, elasticity, national income ideas, and market forms.",
        16,
        [
            story(
                "Economics basics for SSC Finance & Economics paper sit between school micro and intro macro: "
                "demand curves, costs, market structures, and national income vocabulary."
            ),
            h("Micro essentials"),
            bullets(
                [
                    "Demand: inverse price–quantity relation (law of demand); shifts vs movements.",
                    "Supply: usually direct price–quantity relation; determinants of supply.",
                    "Equilibrium: demand = supply; surplus/shortage dynamics.",
                    "Elasticity of demand: %ΔQ / %ΔP; elastic (>1), inelastic (<1), unitary (=1).",
                    "Costs: fixed, variable, total; AC, MC conceptual shapes.",
                    "Markets: perfect competition, monopoly, monopolistic competition, oligopoly — features table.",
                ]
            ),
            h("Macro essentials"),
            table(
                ["Concept", "Cue"],
                [
                    ["GDP / GNP / NNP", "Domestic vs national; net after depreciation"],
                    ["Inflation", "Sustained rise in general price level"],
                    ["Unemployment types", "Frictional, structural, cyclical, seasonal"],
                    ["Fiscal policy", "Govt spending & taxation"],
                    ["Monetary policy", "Central bank tools on money/credit"],
                ],
            ),
            trick(
                "Movement vs shift",
                "Price change → movement along demand curve; other factors (income, tastes) → shift of the curve.",
            ),
            *revise(
                [
                    "Law of demand/supply; equilibrium",
                    "Price elasticity categories",
                    "Market forms features; GDP vs GNP",
                ]
            ),
        ],
    ),
    "Indian Economy": note(
        "Indian Economy — Structure & Development",
        "Sectors, planning legacy, reforms, and contemporary structure for SSC.",
        17,
        [
            story(
                "Indian Economy questions mix structure (sectors, employment) with reform milestones (1991) "
                "and institutional knowledge (RBI, SEBI, NITI Aayog)."
            ),
            h("Structure"),
            bullets(
                [
                    "Primary, secondary, tertiary sectors — changing GDP share toward services.",
                    "Agriculture: monsoon dependence, MSP idea, food security institutions (FCI) cues.",
                    "Industry: MSME importance; public vs private sector roles.",
                    "Services: IT, finance, tourism — major growth driver.",
                    "Demographic dividend idea; human development dimensions.",
                ]
            ),
            h("Planning & reforms"),
            timeline(
                [
                    ("1951", "First Five-Year Plan begins (planning era)"),
                    ("1991", "LPG reforms — liberalisation, privatisation, globalisation thrust"),
                    ("1991+", "SEBI strengthened; financial sector reforms continue"),
                    ("2015", "NITI Aayog replaces Planning Commission"),
                    ("2016–17", "Demonetisation / GST rollout era cues (factual recall)"),
                ]
            ),
            table(
                ["Institution", "Role cue"],
                [
                    ["RBI", "Monetary authority; banking regulation"],
                    ["SEBI", "Securities market regulator"],
                    ["IRDAI", "Insurance regulator"],
                    ["PFRDA", "Pension regulation"],
                    ["NITI Aayog", "Policy think tank; cooperative federalism"],
                ],
            ),
            callout(
                "Poverty and unemployment measurement concepts (HCR, types of unemployment) appear as definition MCQs.",
                "info",
            ),
            *revise(
                [
                    "Sectoral structure & services lead",
                    "1991 reforms meaning",
                    "RBI/SEBI/NITI roles",
                ]
            ),
        ],
    ),
    "Finance Commission & Budget Basics": note(
        "Finance Commission & Budget Basics",
        "Constitutional finance architecture, Budget process, and deficit concepts.",
        18,
        [
            story(
                "This topic is polity–economy crossover gold for SSC: Article 280 Finance Commission, "
                "how the Union Budget is presented, and what each deficit measure means."
            ),
            h("Finance Commission"),
            bullets(
                [
                    "Article 280: Finance Commission constituted by the President every five years (or earlier if needed).",
                    "Recommends distribution of net tax proceeds between Union and States (vertical) and among States (horizontal).",
                    "Also recommends grants-in-aid under Article 275 and measures to augment State funds for panchayats/municipalities (as mandated).",
                    "Recommendations are advisory but carry high political-economic weight; Government tables Action Taken Report.",
                    "Members: Chairperson + four other members (qualifications via Parliament law).",
                ]
            ),
            h("Budget basics"),
            table(
                ["Item", "Meaning"],
                [
                    ["Annual Financial Statement", "Art. 112 — statement of estimated receipts & expenditure"],
                    ["Revenue Budget", "Revenue receipts & revenue expenditure"],
                    ["Capital Budget", "Capital receipts & capital expenditure"],
                    ["Finance Bill", "Tax proposals legalisation"],
                    ["Appropriation Bill", "Authorises withdrawal from Consolidated Fund"],
                    ["Vote on Account", "Interim advance grant if full budget delayed"],
                ],
            ),
            h("Deficit measures (accurate)"),
            bullets(
                [
                    "Revenue deficit: revenue expenditure − revenue receipts.",
                    "Fiscal deficit: total expenditure − (revenue receipts + non-debt capital receipts) — measures borrowing requirement.",
                    "Primary deficit: fiscal deficit − interest payments.",
                    "Effective revenue deficit (where used): revenue deficit − grants for capital asset creation.",
                    "Consolidated Fund, Contingency Fund, Public Account — constitutional funds distinction.",
                ]
            ),
            steps(
                [
                    "Link FC to Article 280 and vertical/horizontal devolution vocabulary.",
                    "For Budget MCQs, identify document vs Bill vs deficit definition.",
                    "Remember presentation in Lok Sabha by Finance Minister; Money Bill path for taxation.",
                ],
                title="Exam framing",
            ),
            trick(
                "Fiscal vs primary",
                "Primary deficit removes interest from fiscal deficit — shows deficit excluding past debt-service burden.",
            ),
            learn_more(
                "GST & fiscal federalism cue",
                "Short bridge to contemporary federal finance.",
                [
                    p(
                        "GST Council (Art. 279A) shapes indirect tax federalism; Finance Commission remains central for tax devolution and grants — do not merge their roles."
                    ),
                ],
            ),
            *revise(
                [
                    "Art. 280 FC functions (vertical/horizontal)",
                    "AFS Art. 112; Finance vs Appropriation Bill",
                    "Revenue, fiscal, primary deficit definitions",
                ]
            ),
        ],
    ),
}
