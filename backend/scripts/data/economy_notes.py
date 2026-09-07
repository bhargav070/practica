"""Comprehensive Economy notes for UPSC Prelims."""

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
    steps,
    story,
    table,
    trick,
)

ECONOMY_NOTES = {
    "National Income": note(
        "National Income — Measuring the Economy",
        "GDP, GNP, NNP, real vs nominal, methods of estimation — the vocabulary of growth.",
        16,
        [
            story(
                "National income accounting is the economy's report card. Prelims rarely asks you to calculate — it asks whether you know what the report card is measuring."
            ),
            h("Core aggregates"),
            table(
                ["Concept", "Meaning"],
                [
                    ["GDP", "Value of final goods & services produced within domestic territory"],
                    ["GNP", "GDP + Net Factor Income from Abroad"],
                    ["NDP/NNP", "After deducting depreciation (consumption of fixed capital)"],
                    ["Market price vs factor cost", "Taxes/subsidies adjustments (GVA frameworks in modern data)"],
                ],
            ),
            diagram(
                "From production to welfare cue",
                ["Output (GVA/GDP)", "Prices (real vs nominal)", "Per capita income", "Distribution questions"],
            ),
            h("Real vs nominal"),
            bullets(
                [
                    "Nominal: current prices.",
                    "Real: constant prices / base year — better for growth comparisons.",
                    "GDP deflator = Nominal GDP / Real GDP × 100.",
                ]
            ),
            h("Methods"),
            bullets(
                [
                    "Production (value added), Income, Expenditure — should reconcile in theory.",
                    "Avoid double counting: count final goods or value added, not every intermediate sale.",
                ]
            ),
            trick("GDP vs GNP", "GDP = domestic territory; GNP adds net income from abroad."),
            callout("India's official national accounts are under MoSPI / NSO frameworks — base years revise over time.", "info"),
            *revise(
                [
                    "GDP/GNP/NNP definitions",
                    "Real vs nominal + deflator",
                    "No double counting of intermediates",
                ]
            ),
        ],
    ),
    "Banking and Finance": note(
        "Banking & Finance — RBI, Banks, Markets",
        "Central banking, monetary tools, banking structure, NPAs, and regulators.",
        18,
        [
            story(
                "Banks turn savings into loans; RBI turns policy into incentives; markets price risk. When any gear jams, Prelims asks you to name the gear."
            ),
            h("RBI — functions"),
            bullets(
                [
                    "Issuer of currency (except one-rupee notes/coins by Government).",
                    "Banker to Government & banker's bank; custodian of reserves.",
                    "Monetary policy; regulation & supervision of banks; forex management.",
                    "MPC sets policy repo rate under flexible inflation targeting.",
                ]
            ),
            table(
                ["Tool", "What it does"],
                [
                    ["Repo rate", "RBI lends to banks against collateral — policy rate signal"],
                    ["Reverse repo", "RBI absorbs liquidity"],
                    ["CRR", "Cash reserve with RBI"],
                    ["SLR", "Liquid assets banks must hold"],
                    ["OMO", "Buy/sell G-secs to manage liquidity"],
                ],
            ),
            h("Banking structure cues"),
            bullets(
                [
                    "Scheduled commercial banks; payments banks & small finance banks — differentiated licences.",
                    "NPA: asset classification & provisioning; PCA framework for weak banks.",
                    "Priority Sector Lending mandates.",
                    "DICGC — deposit insurance.",
                ]
            ),
            h("Other regulators"),
            bullets(
                [
                    "SEBI — securities markets; IRDAI — insurance; PFRDA — pensions.",
                    "Financial inclusion: PMJDY accounts, UPI rails, Account Aggregator frameworks (CA overlap).",
                ]
            ),
            trick("Repo ↑ → credit costlier → demand cools (transmission ideal).", "Direction matters more than decimals."),
            *revise(
                [
                    "RBI functions + MPC",
                    "Repo/CRR/SLR/OMO",
                    "SEBI/IRDAI/PFRDA lanes",
                ]
            ),
        ],
    ),
    "Fiscal Policy": note(
        "Fiscal Policy — Budget, Deficits, Taxes",
        "How government taxes and spends: deficits, FRBM, GST, and Budget documents.",
        17,
        [
            story(
                "Fiscal policy is the government's diary of promises and bills. Deficits tell you whether the diary was funded by income or by borrowing."
            ),
            h("Budget anatomy"),
            bullets(
                [
                    "Revenue budget + capital budget.",
                    "Revenue receipts: tax & non-tax; capital receipts: borrowings, disinvestment, recoveries.",
                    "Revenue expenditure vs capital expenditure (asset creation).",
                    "Finance Bill (tax proposals); Appropriation Bill (authorises withdrawal from Consolidated Fund).",
                ]
            ),
            table(
                ["Deficit", "Formula idea"],
                [
                    ["Revenue deficit", "Revenue expenditure − revenue receipts"],
                    ["Fiscal deficit", "Total expenditure − (revenue receipts + non-debt capital receipts)"],
                    ["Primary deficit", "Fiscal deficit − interest payments"],
                ],
            ),
            h("GST & Centre–State finance"),
            bullets(
                [
                    "GST: destination-based tax on goods & services; GST Council (constitutional).",
                    "Finance Commission recommends tax devolution & grants (Art 280).",
                    "FRBM framework aims at fiscal discipline / debt sustainability narratives.",
                ]
            ),
            trick("Crowding out", "Heavy government borrowing can raise rates and squeeze private investment."),
            callout("Capital expenditure builds assets; interest payments are revenue expenditure.", "warning"),
            *revise(
                [
                    "Three deficits",
                    "Finance vs Appropriation Bill",
                    "GST Council + Finance Commission",
                ]
            ),
        ],
    ),
    "Monetary Policy": note(
        "Monetary Policy — Inflation & Liquidity",
        "Inflation types, targeting framework, and how policy rates try to stabilise prices.",
        14,
        [
            story(
                "Monetary policy is the art of cooling a fever without freezing the patient — raise rates to fight inflation, ease to fight a slump."
            ),
            h("Inflation literacy"),
            bullets(
                [
                    "Inflation: sustained rise in general price level.",
                    "CPI vs WPI; India targets CPI inflation (4% ± 2% band under FIT).",
                    "Headline vs core (core often excludes food/fuel volatility).",
                    "Demand-pull vs cost-push; stagflation = inflation + stagnation.",
                ]
            ),
            steps(
                [
                    "MPC meets; assesses inflation & growth.",
                    "Sets policy repo rate stance.",
                    "Transmission via banks' lending/deposit rates.",
                    "Demand and expectations adjust (idealised chain).",
                ],
                "Policy transmission (simplified)",
            ),
            trick("Tight policy = higher rates to fight high inflation", "Loose policy = opposite."),
            learn_more(
                "Indexes & base years",
                "Only if revising data sources.",
                [
                    p("Know that base years and basket weights change; don't memorise obsolete index numbers without context."),
                ],
            ),
            *revise(
                [
                    "CPI targeting 4%±2%",
                    "Headline vs core",
                    "Repo as primary signal",
                ]
            ),
        ],
    ),
    "External Sector": note(
        "External Sector — Trade, BoP, Forex",
        "Balance of Payments, exchange rates, FDI/FPI, and global institutions.",
        15,
        [
            story(
                "The external sector is India's handshake with the world: goods, services, capital, and currency prices all walk through the same door called BoP."
            ),
            h("Balance of Payments"),
            table(
                ["Account", "Includes"],
                [
                    ["Current account", "Goods, services, income, transfers (e.g., remittances)"],
                    ["Capital/financial account", "FDI, FPI, loans, banking capital etc."],
                ],
            ),
            h("Exchange rate ideas"),
            bullets(
                [
                    "Depreciation: market fall in currency value under float.",
                    "Devaluation: official lowering under pegged regimes.",
                    "RBI intervenes in forex markets; manages reserves.",
                    "Appreciation can hurt exports competitiveness; depreciation can raise import costs.",
                ]
            ),
            h("Capital flows"),
            bullets(
                [
                    "FDI: lasting interest — generally more stable.",
                    "FPI: portfolio flows — more volatile.",
                    "Convertibility: India — current account convertible; capital account managed/partial.",
                ]
            ),
            h("Institutions"),
            bullets(
                [
                    "IMF — BoP support / monetary cooperation; World Bank — development finance; WTO — trade rules; ADB — regional.",
                ]
            ),
            trick("Dutch disease", "Resource boom → currency strength → manufacturing competitiveness hurt."),
            *revise(
                [
                    "Current vs capital account",
                    "Depreciation vs devaluation",
                    "FDI vs FPI stability",
                ]
            ),
        ],
    ),
}
