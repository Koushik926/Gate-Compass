"""
Database Initialization Script for GATE Compass

This script:
1. Creates all database tables
2. Populates with standard GATE CSE subjects
3. Adds common topics for each subject
4. Sets up initial configuration

Usage:
    python init_db.py
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent))

from database import engine, SessionLocal, Base, Settings
from models.models import Subject, Topic
from sqlalchemy.exc import IntegrityError


# Standard GATE CSE Subjects
GATE_SUBJECTS = [
    {
        "code": "DSA",
        "name": "Data Structures and Algorithms",
        "description": "Arrays, Linked Lists, Stacks, Queues, Trees, Graphs, Sorting, Searching, Hashing, Dynamic Programming"
    },
    {
        "code": "OS",
        "name": "Operating Systems",
        "description": "Processes, Threads, Synchronization, Deadlocks, Memory Management, File Systems, I/O Systems"
    },
    {
        "code": "DBMS",
        "name": "Database Management Systems",
        "description": "ER Model, Relational Model, SQL, Normalization, Transactions, Concurrency Control, Indexing"
    },
    {
        "code": "CN",
        "name": "Computer Networks",
        "description": "OSI Model, TCP/IP, Routing, Error Detection, Flow Control, Network Security"
    },
    {
        "code": "CO",
        "name": "Computer Organization and Architecture",
        "description": "Number Systems, Boolean Algebra, Combinational Circuits, Sequential Circuits, Memory Organization, Cache, Pipelining"
    },
    {
        "code": "TOC",
        "name": "Theory of Computation",
        "description": "Finite Automata, Regular Languages, Context-Free Grammars, Pushdown Automata, Turing Machines, Decidability"
    },
    {
        "code": "DM",
        "name": "Discrete Mathematics",
        "description": "Sets, Relations, Functions, Logic, Graphs, Combinatorics, Probability"
    },
    {
        "code": "DLD",
        "name": "Digital Logic Design",
        "description": "Boolean Algebra, Logic Gates, K-Maps, Combinational Circuits, Sequential Circuits, Counters, Registers"
    },
    {
        "code": "CD",
        "name": "Compiler Design",
        "description": "Lexical Analysis, Parsing, Syntax-Directed Translation, Code Generation, Code Optimization"
    },
    {
        "code": "PL",
        "name": "Programming Languages",
        "description": "Programming Paradigms, Data Types, Control Structures, Functions, Recursion, Parameter Passing"
    },
    {
        "code": "GA",
        "name": "General Aptitude",
        "description": "Verbal Ability, Numerical Ability, Logical Reasoning, Analytical Skills"
    }
]

# Topics for each subject
SUBJECT_TOPICS = {
    "DSA": [
        {"name": "Arrays and Strings", "subtopics": "1D Arrays, 2D Arrays, String Manipulation, Pattern Matching"},
        {"name": "Linked Lists", "subtopics": "Singly Linked List, Doubly Linked List, Circular Linked List"},
        {"name": "Stacks and Queues", "subtopics": "Stack Operations, Queue Operations, Priority Queue, Deque"},
        {"name": "Trees", "subtopics": "Binary Trees, BST, AVL Trees, Heaps, B-Trees, B+ Trees"},
        {"name": "Graphs", "subtopics": "Graph Representation, BFS, DFS, Shortest Path, MST, Topological Sort"},
        {"name": "Hashing", "subtopics": "Hash Functions, Collision Resolution, Open Addressing, Chaining"},
        {"name": "Sorting Algorithms", "subtopics": "Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort, Heap Sort"},
        {"name": "Searching Algorithms", "subtopics": "Linear Search, Binary Search, Interpolation Search"},
        {"name": "Dynamic Programming", "subtopics": "Memoization, Tabulation, LCS, LIS, Knapsack, Matrix Chain Multiplication"},
        {"name": "Greedy Algorithms", "subtopics": "Activity Selection, Huffman Coding, Fractional Knapsack"},
        {"name": "Divide and Conquer", "subtopics": "Merge Sort, Quick Sort, Binary Search, Strassen's Matrix Multiplication"},
        {"name": "Backtracking", "subtopics": "N-Queens, Subset Sum, Hamiltonian Cycle, Graph Coloring"}
    ],
    "OS": [
        {"name": "Process Management", "subtopics": "Process States, PCB, Context Switching, Process Creation"},
        {"name": "CPU Scheduling", "subtopics": "FCFS, SJF, Priority, Round Robin, Multilevel Queue"},
        {"name": "Process Synchronization", "subtopics": "Critical Section, Mutex, Semaphores, Monitors"},
        {"name": "Deadlocks", "subtopics": "Deadlock Conditions, Prevention, Avoidance, Detection, Recovery"},
        {"name": "Memory Management", "subtopics": "Contiguous Allocation, Paging, Segmentation, Virtual Memory"},
        {"name": "Page Replacement", "subtopics": "FIFO, LRU, Optimal, Clock Algorithm"},
        {"name": "File Systems", "subtopics": "File Operations, Directory Structure, File Allocation Methods"},
        {"name": "Disk Scheduling", "subtopics": "FCFS, SSTF, SCAN, C-SCAN, LOOK"},
        {"name": "I/O Systems", "subtopics": "I/O Hardware, Polling, Interrupts, DMA"},
        {"name": "Threads", "subtopics": "Multithreading Models, Thread Libraries, Thread Synchronization"}
    ],
    "DBMS": [
        {"name": "ER Model", "subtopics": "Entities, Attributes, Relationships, Cardinality, ER Diagrams"},
        {"name": "Relational Model", "subtopics": "Relations, Keys, Relational Algebra, Tuple Calculus"},
        {"name": "SQL", "subtopics": "DDL, DML, DCL, Joins, Subqueries, Aggregation"},
        {"name": "Normalization", "subtopics": "Functional Dependencies, 1NF, 2NF, 3NF, BCNF, Decomposition"},
        {"name": "Transactions", "subtopics": "ACID Properties, Transaction States, Serializability"},
        {"name": "Concurrency Control", "subtopics": "Locks, 2PL, Timestamp Ordering, Deadlock Handling"},
        {"name": "Recovery", "subtopics": "Log-Based Recovery, Checkpoints, ARIES"},
        {"name": "Indexing", "subtopics": "Primary Index, Secondary Index, B-Tree, B+ Tree, Hash Index"},
        {"name": "Query Optimization", "subtopics": "Query Processing, Cost Estimation, Query Plans"}
    ],
    "CN": [
        {"name": "OSI Model", "subtopics": "7 Layers, Functions of Each Layer, Protocol Data Units"},
        {"name": "TCP/IP Model", "subtopics": "4 Layers, Comparison with OSI, Protocol Stack"},
        {"name": "Data Link Layer", "subtopics": "Framing, Error Detection, Flow Control, MAC Protocols"},
        {"name": "Network Layer", "subtopics": "IP Addressing, Subnetting, CIDR, Routing Algorithms"},
        {"name": "Transport Layer", "subtopics": "TCP, UDP, Connection Management, Flow Control, Congestion Control"},
        {"name": "Application Layer", "subtopics": "HTTP, FTP, SMTP, DNS, DHCP"},
        {"name": "Error Detection", "subtopics": "Parity, CRC, Checksums, Hamming Code"},
        {"name": "Routing Protocols", "subtopics": "Distance Vector, Link State, RIP, OSPF, BGP"},
        {"name": "Network Security", "subtopics": "Encryption, Digital Signatures, SSL/TLS, Firewall"}
    ],
    "CO": [
        {"name": "Number Systems", "subtopics": "Binary, Octal, Decimal, Hexadecimal, Conversions"},
        {"name": "Boolean Algebra", "subtopics": "Laws, Theorems, Logic Gates, SOP, POS"},
        {"name": "Combinational Circuits", "subtopics": "Adders, Subtractors, Multiplexers, Decoders, Encoders"},
        {"name": "Sequential Circuits", "subtopics": "Flip-Flops, Registers, Counters, State Machines"},
        {"name": "Memory Organization", "subtopics": "RAM, ROM, Cache Memory, Virtual Memory, Memory Hierarchy"},
        {"name": "Cache Memory", "subtopics": "Mapping Techniques, Replacement Policies, Write Policies"},
        {"name": "Instruction Set", "subtopics": "RISC vs CISC, Addressing Modes, Instruction Formats"},
        {"name": "Pipelining", "subtopics": "Pipeline Stages, Hazards, Pipeline Performance"},
        {"name": "I/O Organization", "subtopics": "I/O Techniques, DMA, Interrupts"}
    ],
    "TOC": [
        {"name": "Finite Automata", "subtopics": "DFA, NFA, NFA to DFA Conversion, Minimization"},
        {"name": "Regular Languages", "subtopics": "Regular Expressions, Regular Grammars, Pumping Lemma"},
        {"name": "Context-Free Grammars", "subtopics": "CFG, Derivations, Parse Trees, Ambiguity"},
        {"name": "Pushdown Automata", "subtopics": "PDA, PDA to CFG Conversion, DPDA"},
        {"name": "Turing Machines", "subtopics": "TM Definition, Church-Turing Thesis, TM Variants"},
        {"name": "Decidability", "subtopics": "Decidable Languages, Undecidable Problems, Halting Problem"},
        {"name": "Complexity Theory", "subtopics": "P vs NP, NP-Complete, NP-Hard, Cook-Levin Theorem"}
    ],
    "DM": [
        {"name": "Set Theory", "subtopics": "Sets, Operations, Cardinality, Power Set, Venn Diagrams"},
        {"name": "Relations", "subtopics": "Types of Relations, Properties, Equivalence Relations, Partial Order"},
        {"name": "Functions", "subtopics": "Types of Functions, Composition, Inverse, Bijection"},
        {"name": "Mathematical Logic", "subtopics": "Propositional Logic, Predicate Logic, Inference Rules"},
        {"name": "Graph Theory", "subtopics": "Graph Types, Degree, Paths, Cycles, Trees, Planar Graphs"},
        {"name": "Combinatorics", "subtopics": "Permutations, Combinations, Binomial Theorem, Pigeonhole Principle"},
        {"name": "Probability", "subtopics": "Probability Basics, Conditional Probability, Bayes Theorem, Random Variables"}
    ],
    "DLD": [
        {"name": "Logic Gates", "subtopics": "AND, OR, NOT, NAND, NOR, XOR, XNOR"},
        {"name": "K-Maps", "subtopics": "2-Variable, 3-Variable, 4-Variable K-Maps, Don't Care Conditions"},
        {"name": "Adders and Subtractors", "subtopics": "Half Adder, Full Adder, Ripple Carry Adder, Carry Look-ahead Adder"},
        {"name": "Multiplexers and Demultiplexers", "subtopics": "MUX, DEMUX, Implementation of Boolean Functions"},
        {"name": "Encoders and Decoders", "subtopics": "Priority Encoder, BCD to 7-Segment Decoder"},
        {"name": "Flip-Flops", "subtopics": "SR, D, JK, T Flip-Flops, Master-Slave FF"},
        {"name": "Registers", "subtopics": "Shift Registers, Serial/Parallel Registers, Universal Register"},
        {"name": "Counters", "subtopics": "Asynchronous Counters, Synchronous Counters, Ring Counter, Johnson Counter"}
    ],
    "CD": [
        {"name": "Lexical Analysis", "subtopics": "Tokens, Lexemes, Regular Expressions, Finite Automata"},
        {"name": "Syntax Analysis", "subtopics": "Parsing, Top-Down Parsing, Bottom-Up Parsing, Parse Trees"},
        {"name": "LL Parsing", "subtopics": "LL(1), First and Follow Sets, Predictive Parser"},
        {"name": "LR Parsing", "subtopics": "SLR, LALR, CLR, Parsing Tables"},
        {"name": "Semantic Analysis", "subtopics": "Type Checking, Symbol Table, Attribute Grammars"},
        {"name": "Intermediate Code Generation", "subtopics": "Three-Address Code, Quadruples, Triples"},
        {"name": "Code Optimization", "subtopics": "Constant Folding, Dead Code Elimination, Loop Optimization"},
        {"name": "Code Generation", "subtopics": "Target Code, Register Allocation, Instruction Selection"}
    ],
    "PL": [
        {"name": "Programming Paradigms", "subtopics": "Imperative, Declarative, Functional, OOP"},
        {"name": "Data Types", "subtopics": "Primitive, Composite, Type Systems, Type Checking"},
        {"name": "Control Structures", "subtopics": "Conditional, Loops, Jump Statements"},
        {"name": "Functions and Procedures", "subtopics": "Function Definition, Recursion, Higher-Order Functions"},
        {"name": "Parameter Passing", "subtopics": "Call by Value, Call by Reference, Call by Name"},
        {"name": "Scope and Binding", "subtopics": "Static Scoping, Dynamic Scoping, Binding Time"}
    ],
    "GA": [
        {"name": "Verbal Ability", "subtopics": "Grammar, Vocabulary, Comprehension, Sentence Correction"},
        {"name": "Numerical Ability", "subtopics": "Arithmetic, Algebra, Geometry, Data Interpretation"},
        {"name": "Logical Reasoning", "subtopics": "Syllogisms, Analogies, Series, Puzzles"},
        {"name": "Analytical Skills", "subtopics": "Pattern Recognition, Critical Thinking, Problem Solving"}
    ]
}


def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully")


def populate_subjects(db):
    """Populate database with GATE subjects"""
    print("\nPopulating subjects...")
    
    for subject_data in GATE_SUBJECTS:
        try:
            subject = Subject(
                code=subject_data["code"],
                name=subject_data["name"],
                description=subject_data["description"]
            )
            db.add(subject)
            db.commit()
            print(f"✓ Added subject: {subject_data['name']}")
        except IntegrityError:
            db.rollback()
            print(f"  → Subject '{subject_data['name']}' already exists, skipping")


def populate_topics(db):
    """Populate database with topics for each subject"""
    print("\nPopulating topics...")
    
    for subject_code, topics in SUBJECT_TOPICS.items():
        # Get subject ID
        subject = db.query(Subject).filter(Subject.code == subject_code).first()
        
        if not subject:
            print(f"✗ Subject with code '{subject_code}' not found, skipping topics")
            continue
        
        print(f"\n  Adding topics for {subject.name}:")
        
        for topic_data in topics:
            try:
                topic = Topic(
                    subject_id=subject.id,
                    name=topic_data["name"],
                    subtopic=topic_data["subtopics"]
                )
                db.add(topic)
                db.commit()
                print(f"    ✓ {topic_data['name']}")
            except IntegrityError:
                db.rollback()
                print(f"    → Topic '{topic_data['name']}' already exists, skipping")


def verify_data(db):
    """Verify that data was inserted correctly"""
    print("\n" + "="*60)
    print("Database Verification")
    print("="*60)
    
    total_subjects = db.query(Subject).count()
    total_topics = db.query(Topic).count()
    
    print(f"\n✓ Total Subjects: {total_subjects}")
    print(f"✓ Total Topics: {total_topics}")
    
    print("\nSubjects Summary:")
    subjects = db.query(Subject).all()
    for subject in subjects:
        topic_count = db.query(Topic).filter(Topic.subject_id == subject.id).count()
        print(f"  • {subject.code}: {subject.name} ({topic_count} topics)")


def main():
    """Main initialization function"""
    print("="*60)
    print("GATE Compass - Database Initialization")
    print("="*60)
    
    # Create tables
    create_tables()
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Populate data
        populate_subjects(db)
        populate_topics(db)
        
        # Verify
        verify_data(db)
        
        print("\n" + "="*60)
        print("✓ Database initialization completed successfully!")
        print("="*60)
        print("\nYou can now:")
        print("1. Run the backend: uvicorn main:app --reload")
        print("2. Process question papers: python data/question_parser.py")
        print("3. Start the frontend: npm run dev (in frontend directory)")
        print("\n")
        
    except Exception as e:
        print(f"\n✗ Error during initialization: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
