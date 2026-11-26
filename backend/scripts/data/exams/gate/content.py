"""GATE CS + GA + Engineering Mathematics — syllabus-sized medium bank."""

from __future__ import annotations

from data.exams.common.notes_builder import notes_from_specs
from data.exams.common.pack import card

S = "_subject_"


def _c(topic, diff, prompt, correct, w1, w2, w3, expl, **kw):
    return card(S, topic, diff, prompt, correct, (w1, w2, w3), expl, **kw)


def gate_cards() -> list[dict]:
    q: list[dict] = []
    T = "Verbal & Numerical Aptitude"
    q += [
        _c(T, "easy", "If all Bloops are Razzies and some Razzies are Lazzies, some Bloops are Lazzies?", "Does not necessarily follow", "Always follows", "Never possible", "Equivalent to all Lazzies are Bloops",
           "Classic GATE GA syllogism."),
        _c(T, "medium", "A train 100 m at 18 km/h crosses a pole in?", "20 s", "18 s", "10 s", "5.5 s",
           "18 km/h=5 m/s; 100/5=20."),
        _c(T, "hard", "Log2 32 = ?", "5", "4", "16", "2",
           "2^5=32."),
        _c(T, "medium", "The odd one: 2, 3, 5, 9, 11", "9", "11", "2", "3",
           "9 not prime."),
        _c(T, "easy", "Synonym of 'mitigate'?", "alleviate", "aggravate", "ignore", "invent",
           "GA verbal."),
        _c(T, "hard", "Work: A 6 days B 12 days together?", "4 days", "9 days", "18 days", "3 days",
           "1/6+1/12=1/4."),
        _c(T, "easy", "Percentage 15% of 200?", "30", "15", "45", "20",
           "0.15×200."),
        _c(T, "medium", "Mean of 2,4,6,8,10?", "6", "5", "8", "30",
           "30/5=6."),
    ]
    T = "Linear Algebra & Calculus"
    q += [
        _c(T, "easy", "Identity matrix diagonal entries are?", "1", "0", "−1", "∞",
           "I n×n."),
        _c(T, "medium", "det of [[1,0],[0,1]] is?", "1", "0", "2", "−1",
           "Identity."),
        _c(T, "medium", "Rank of a zero matrix is?", "0", "1", "n", "undefined always",
           "All rows zero."),
        _c(T, "hard", "Eigenvalues of a triangular matrix are?", "The diagonal entries", "Always 0", "Always 1", "Row sums only",
           "Standard."),
        _c(T, "easy", "d/dx (x^n) = ?", "n x^{n−1}", "x^n", "n x^{n+1}", "x/n",
           "Power rule."),
        _c(T, "hard", "∇·(∇×F) for smooth F is?", "0", "∇²F", "F", "1",
           "Div curl = 0."),
        _c(T, "medium", "∫ e^x dx = ?", "e^x + C", "x e^x", "ln x", "1/x",
           "Standard."),
        _c(T, "easy", "A matrix is singular if det is?", "0", "1", "−1", "2",
           "Non-invertible."),
    ]
    T = "Discrete Maths Probability & Graph Theory"
    q += [
        _c(T, "easy", "Number of subsets of an n-set?", "2^n", "n!", "n²", "n",
           "Including empty set."),
        _c(T, "medium", "Pigeonhole: 6 pigeons 5 holes ⇒ some hole has?", "At least 2", "Exactly 6", "0", "5 always",
           "Classic."),
        _c(T, "medium", "A tree with n vertices has how many edges?", "n−1", "n", "n+1", "2n",
           "Connected acyclic."),
        _c(T, "hard", "Handshaking lemma: sum of degrees = ?", "2|E|", "|E|", "|V|", "2|V|",
           "Graph theory."),
        _c(T, "easy", "P(A)+P(A^c)=?", "1", "0", "P(A)", "2",
           "Complement."),
        _c(T, "hard", "Bayes' theorem relates?", "Posterior via likelihood and prior", "Only mean and variance", "Only graphs", "Only matrices",
           "P(H|E)∝P(E|H)P(H)."),
        _c(T, "medium", "Complete graph K_4 has edges?", "6", "4", "8", "12",
           "n(n−1)/2=6."),
        _c(T, "easy", "Relation that is reflexive, symmetric, transitive is?", "Equivalence relation", "Partial order only (antisym)", "Function", "Multiset",
           "Partitions."),
    ]
    T = "Digital Logic & COA"
    q += [
        _c(T, "easy", "NAND is?", "Universal gate", "Only AND", "Only OR", "Not a gate",
           "Can implement any Boolean function."),
        _c(T, "easy", "1's complement of 0101 is?", "1010", "0101", "1011", "0010",
           "Bit flip."),
        _c(T, "medium", "Full adder sums?", "Three bits (A,B,Cin) to Sum and Cout", "Two bits only", "Four bits to one", "Only AND",
           "Standard."),
        _c(T, "medium", "Direct mapped cache: a block maps to?", "Exactly one line", "Any line", "All lines", "No line",
           "Index bits."),
        _c(T, "hard", "CPI × clock period × IC = ?", "CPU time", "Hit rate", "Bandwidth only", "Opcode count only",
           "Performance equation."),
        _c(T, "easy", "Program counter holds?", "Address of next instruction", "ALU result only", "Stack only", "Cache tag only",
           "PC."),
        _c(T, "hard", "Write-back cache writes to memory?", "When a dirty block is replaced", "On every store immediately only (that's write-through)", "Never", "Only on read",
           "Dirty bit."),
        _c(T, "medium", "Pipeline speedup ideal n stages is about?", "n (ignoring hazards)", "1/n", "n²", "0",
           "Hazards reduce it."),
    ]
    T = "Programming Data Structures & Algorithms"
    q += [
        _c(T, "easy", "Worst-case binary search on sorted n is?", "Θ(log n)", "Θ(n)", "Θ(n²)", "Θ(1) always",
           "Halving."),
        _c(T, "easy", "Stack is?", "LIFO", "FIFO", "Random", "Priority only",
           "Push/pop."),
        _c(T, "medium", "Queue is?", "FIFO", "LIFO", "Sorted tree", "Hash only",
           "Enqueue/dequeue."),
        _c(T, "medium", "DFS uses typically?", "Stack (recursion stack)", "Only a queue as BFS", "Only hashing", "Only sorting",
           "BFS uses queue."),
        _c(T, "hard", "Master theorem T(n)=2T(n/2)+n is?", "Θ(n log n)", "Θ(n)", "Θ(n²)", "Θ(log n)",
           "Mergesort shape."),
        _c(T, "easy", "Array access by index is?", "O(1)", "O(n) always", "O(log n) always", "O(n²)",
           "Random access."),
        _c(T, "hard", "Dijkstra requires?", "Non-negative edge weights", "Negative cycles allowed freely", "Only undirected unweighted", "Sorted arrays only",
           "Bellman-Ford handles negatives (no neg cycle)."),
        _c(T, "medium", "Hash table expected search (good hash) is?", "O(1)", "O(n log n)", "O(n²)", "O(2^n)",
           "Average."),
    ]
    T = "TOC & Compiler Design"
    q += [
        _c(T, "easy", "Regular languages are accepted by?", "DFA/NFA", "Only TM", "Only unrestricted grammar", "Only CFL that are not regular",
           "Type-3."),
        _c(T, "medium", "{a^n b^n | n≥0} is?", "CFL not regular", "Regular", "Not CFL", "Finite always",
           "Classic PDA."),
        _c(T, "medium", "Pumping lemma for regular languages is used to?", "Prove non-regularity (typically)", "Prove regularity always", "Parse C", "Allocate registers",
           "Necessary condition."),
        _c(T, "hard", "Halting problem is?", "Undecidable", "Decidable in O(1)", "Regular", "A sorting problem",
           "Turing."),
        _c(T, "easy", "Lexical analysis produces?", "Tokens", "Object code", "Register allocation", "Only parse trees",
           "Compiler front end."),
        _c(T, "hard", "LR parsers are?", "Bottom-up", "Only top-down recursive descent", "Only lexical", "Only interpreters",
           "Shift-reduce."),
        _c(T, "medium", "FIRST/FOLLOW sets are used in?", "Predictive parsing", "Paging", "Cache tags", "Deadlock avoidance",
           "LL."),
        _c(T, "easy", "CFG generates?", "Context-free languages", "Only regular always", "Only recursively enumerable that aren't CF", "Only finite languages",
           "Type-2."),
    ]
    T = "Operating Systems"
    q += [
        _c(T, "easy", "Process vs thread: threads of a process share?", "Address space (typically)", "Nothing ever", "Only PIDs uniquely always as processes", "Disk controllers only",
           "TCB vs PCB."),
        _c(T, "medium", "Deadlock four conditions include?", "Mutual exclusion, hold-and-wait, no preemption, circular wait", "Only paging", "Only RAID", "Only DNS",
           "Coffman."),
        _c(T, "medium", "Paging avoids?", "External fragmentation (of process memory as contiguous)", "All internal fragmentation", "All page faults", "Need for MMU always in theory without hardware",
           "Fixed pages."),
        _c(T, "hard", "Belady's anomaly associated with?", "FIFO page replacement", "LRU", "Optimal", "LFU never",
           "More frames can mean more faults for FIFO."),
        _c(T, "easy", "Context switch saves?", "Process/thread CPU state", "Only disk cache", "Only compiler AST", "Only IP address",
           "OS."),
        _c(T, "hard", "Semaphore wait (P) on 0?", "Blocks", "Always increments and runs", "Deletes the process", "Ignores",
           "Sync."),
        _c(T, "medium", "Round robin uses?", "Time quantum + FIFO ready queue", "SJF only", "Priority aging never", "SSTF",
           "Scheduling."),
        _c(T, "easy", "Kernel mode can?", "Execute privileged instructions", "Never access devices", "Only user malloc", "Only print",
           "Protection rings."),
    ]
    T = "DBMS"
    q += [
        _c(T, "easy", "Primary key must be?", "Unique and not null", "Always composite", "Always a date", "Duplicable",
           "Relational."),
        _c(T, "medium", "2NF forbids?", "Partial dependency of non-prime on part of candidate key", "All FDs", "Transitive only (that's 3NF flavour)", "Multivalued only (4NF)",
           "Normalization."),
        _c(T, "medium", "ACID: I stands for?", "Isolation", "Indexing", "Internet", "Insertion",
           "Transactions."),
        _c(T, "hard", "Conflict serializability is tested via?", "Precedence/conflict graph acyclicity", "Only 1NF", "Only RAID", "Only LRU",
           "Concurrency."),
        _c(T, "easy", "SQL SELECT is?", "Query / retrieve rows", "Always delete", "Always create index only", "A DDL-only statement always",
           "DML-ish query."),
        _c(T, "hard", "B+ tree leaf nodes are?", "Linked and hold all records/keys at leaves", "Only internal hashes", "Unsorted always", "Binary heaps only",
           "Indexing."),
        _c(T, "medium", "Foreign key references?", "A candidate/primary key of another (or same) relation", "Any random column with duplicates freely as PK", "Only floats", "Only views",
           "Referential integrity."),
        _c(T, "easy", "JOIN combines?", "Rows of tables by a condition", "Only indexes", "Only logs", "Only users",
           "Relational algebra."),
    ]
    T = "Computer Networks"
    q += [
        _c(T, "easy", "OSI has how many layers?", "7", "4", "5", "3",
           "ISO OSI."),
        _c(T, "easy", "IP is primarily?", "Network layer (internetworking)", "Physical signalling only", "Application HTTP only", "Session tokens only",
           "TCP/IP."),
        _c(T, "medium", "TCP is?", "Connection-oriented reliable byte stream", "Unreliable datagram only (that's UDP)", "Physical encoding", "A routing protocol like OSPF",
           "Transport."),
        _c(T, "medium", "UDP is?", "Connectionless datagram", "Reliable ordered always", "Link encryption", "DNS only as a layer",
           "Transport."),
        _c(T, "hard", "CSMA/CD is associated with?", "Classic Ethernet collision detection", "Go-Back-N only", "RIP only", "TLS only",
           "MAC."),
        _c(T, "easy", "HTTP typically uses port?", "80 (443 for HTTPS)", "21 only", "25 only", "53 only",
           "Well-known."),
        _c(T, "hard", "Distance vector routing can have?", "Count-to-infinity problem", "No loops ever by definition", "Only flooding", "Only NAT",
           "Bellman-Ford routing."),
        _c(T, "medium", "IPv4 address is?", "32 bits", "128 bits (that's IPv6)", "16 bits", "64 bits",
           "Dotted decimal."),
    ]
    return q


GATE_SUBJECT_TOPICS: dict[str, list[str]] = {
    "General Aptitude": ["Verbal & Numerical Aptitude"],
    "Engineering Mathematics": ["Linear Algebra & Calculus", "Discrete Maths Probability & Graph Theory"],
    "Digital Logic & COA": ["Digital Logic & COA"],
    "Programming DS & Algorithms": ["Programming Data Structures & Algorithms"],
    "TOC & Compilers": ["TOC & Compiler Design"],
    "Operating Systems": ["Operating Systems"],
    "DBMS": ["DBMS"],
    "Computer Networks": ["Computer Networks"],
}

GATE_SUBJECTS = list(GATE_SUBJECT_TOPICS)


def gate_notes() -> dict[str, dict]:
    def n(summary, why, sections, **kw):
        return dict(summary=summary, why=why, sections=sections, **kw)

    return notes_from_specs({
        "Verbal & Numerical Aptitude": n(
            "GATE GA: verbal, numerical, spatial. 15 marks — high ROI.",
            "Do not skip GA. 15 marks with school maths + RC is easier than a hard CN numerical.",
            [("Verbal", ["Syllogism, words, sentence completion."]), ("Numerical", ["Percent, ratio, speed, work, logs, sets."])],
            minutes=12, checklist=["Syllogism", "Speed work %", "Data interpretation light"],
        ),
        "Linear Algebra & Calculus": n(
            "Matrices, rank, eigenvalues, derivatives, integrals, vector calculus identities.",
            "GATE CS maths is short but sharp. Eigenvalues of triangular matrices and det=0 invertibility appear often.",
            [("LA", ["Rank, inverse, eigenvalues, systems Ax=b."]), ("Calculus", ["Limits, max-min, multiple integrals as asked, div/curl identities."])],
            formulas=[["Power rule", "d/dx x^n = n x^{n-1}"], ["Singular", "det=0"]],
            minutes=18, checklist=["Eigenvalues", "Rank", "Standard integrals"],
        ),
        "Discrete Maths Probability & Graph Theory": n(
            "Sets, relations, combinatorics, probability, graphs, trees.",
            "Count carefully. Trees n−1 edges; 2^n subsets; Bayes in one line.",
            [("Graphs", ["Degree sum 2E, trees, bipartite, connectivity."]), ("Probability", ["Independence, Bayes, expectation linearity."])],
            minutes=18, checklist=["2^n", "Tree edges", "Bayes"],
        ),
        "Digital Logic & COA": n(
            "Boolean algebra, combinational/sequential, number systems, cache, pipeline, performance.",
            "Cache mapping + write policies + pipeline hazards are the COA cluster.",
            [("DLD", ["Universal gates, mux, flip-flops, 1s/2s complement."]), ("COA", ["CPI equation, cache, virtual memory vs cache, pipeline."])],
            minutes=18, checklist=["NAND universal", "CPU time", "Write-back vs through"],
        ),
        "Programming Data Structures & Algorithms": n(
            "C/Java-style snippets, stacks/queues/trees/heaps/hash, sorting, graphs, complexity.",
            "Asymptotics + one standard algorithm proof-of-correctness (Dijkstra non-negative) every year.",
            [("DS", ["Array O(1) index, list vs array, BST vs heap."]), ("Algo", ["Master theorem, greedy/DP identification, BFS/DFS, shortest paths."])],
            minutes=20, checklist=["log n search", "Master theorem", "Dijkstra condition"],
        ),
        "TOC & Compiler Design": n(
            "Chomsky hierarchy, DFA/NFA/regex, CFL/PDA, decidability, lexer, parsers, FIRST/FOLLOW.",
            "a^n b^n is the mascot CFL. Halting problem is the mascot undecidable.",
            [("TOC", ["Regular vs CFL vs CSL vs RE; pumping; TM."]), ("CD", ["Phases, lexer, LL/LR, syntax-directed basics."])],
            minutes=18, checklist=["DFA", "a^n b^n", "LR bottom-up"],
        ),
        "Operating Systems": n(
            "Processes/threads, scheduling, sync, deadlock, memory, paging, replacement.",
            "Draw Gantt charts for scheduling numericals; know Coffman conditions by heart.",
            [("Sync", ["Race, mutex, semaphore, deadlock vs starvation."]), ("Memory", ["Paging, TLB, FIFO Belady, LRU stack property."])],
            minutes=18, checklist=["Four deadlock", "Belady FIFO", "RR quantum"],
        ),
        "DBMS": n(
            "ER/relational, keys, SQL, NF, transactions, indexing.",
            "Normalization definitions must be precise (partial vs transitive).",
            [("Design", ["Keys, FDs, 1NF–BCNF."]), ("Runtime", ["ACID, conflict serializability, B+ trees, joins."])],
            minutes=16, checklist=["2NF/3NF", "ACID", "Conflict graph"],
        ),
        "Computer Networks": n(
            "Layers, IP/TCP/UDP, Ethernet, routing, reliability.",
            "Stop mixing TCP (reliable) and UDP. IPv4 32-bit vs IPv6 128-bit.",
            [("Stack", ["OSI vs TCP/IP mapping."]), ("Protocols", ["TCP handshake idea, sliding window, DV vs LS routing."])],
            minutes=16, checklist=["7 layers", "TCP vs UDP", "IPv4 32"],
        ),
    })
