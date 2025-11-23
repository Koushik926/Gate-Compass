# Operating Systems - Chapter 7: Deadlocks

## Introduction to Deadlocks

A **deadlock** is a situation in which a set of processes are blocked because each process is holding a resource and waiting for another resource acquired by some other process.

### Real-World Analogy

Imagine two trains approaching each other on the same track. Each train must wait for the other to move before it can proceed. If neither moves, they are deadlocked.

## System Model

A system consists of resources **R₁, R₂, ..., Rₘ** distributed among competing processes **P₁, P₂, ..., Pₙ**.

### Resource Types

1. **Physical Resources**: CPU cycles, memory space, I/O devices
2. **Logical Resources**: Files, semaphores, shared data structures

### Resource Characteristics

- **Preemptable**: Can be taken away from process (e.g., CPU)
- **Non-preemptable**: Cannot be taken away without causing failure (e.g., printer)

## The Four Coffman Conditions

Deadlock can occur if and only if ALL four conditions hold simultaneously:

### 1. Mutual Exclusion

At least one resource must be held in a non-sharable mode. Only one process can use the resource at a time.

**Example**: A printer can only be used by one process at a time.

### 2. Hold and Wait

A process holding at least one resource is waiting to acquire additional resources held by other processes.

**Example**: Process P1 holds Resource A and waits for Resource B, which is held by P2.

### 3. No Preemption

Resources cannot be forcibly removed from the processes holding them until the resources are used to completion.

**Example**: Once a process acquires a semaphore, it cannot be taken away until the process releases it.

### 4. Circular Wait

There exists a set {P₀, P₁, ..., Pₙ} of waiting processes such that:
- P₀ is waiting for a resource held by P₁
- P₁ is waiting for a resource held by P₂
- ...
- Pₙ is waiting for a resource held by P₀

**Example**: 
```
P1 → holds A, waits for B
P2 → holds B, waits for C
P3 → holds C, waits for A
```

## Resource Allocation Graph (RAG)

A directed graph used to detect deadlocks visually.

### Components:

- **Process (P)**: Represented by circle
- **Resource Type (R)**: Represented by square
- **Request Edge**: Pi → Rj (process requests resource)
- **Assignment Edge**: Rj → Pi (resource assigned to process)

### Deadlock Detection in RAG:

- **If no cycles**: No deadlock
- **If cycle exists**:
  - Single instance per resource type → Deadlock
  - Multiple instances per resource type → Possibly deadlock

## Methods for Handling Deadlocks

### 1. Deadlock Prevention

Ensure that at least one of the four necessary conditions cannot hold.

#### Breaking Mutual Exclusion
- Make resources sharable (not always possible)
- Example: Read-only files can be shared

#### Breaking Hold and Wait
- **Protocol 1**: Require process to request all resources at once
  - Advantage: Prevents deadlock
  - Disadvantage: Low resource utilization, starvation possible

- **Protocol 2**: Release all resources before requesting new ones
  - Advantage: More flexible
  - Disadvantage: Repeated acquisition/release overhead

#### Breaking No Preemption
- If process requests unavailable resource, release all currently held resources
- Resources are preempted only when process is waiting
- **Applicable to**: CPU registers, memory (can save state)
- **Not applicable to**: Printers, tape drives

#### Breaking Circular Wait
- **Resource Ordering**: Impose total ordering on all resource types
- Process can request resources only in increasing order of enumeration

**Example**:
```
Resources: R1, R2, R3, R4 (ordered)
Valid: Request R1, then R3, then R4
Invalid: Request R3, then R1 (violates ordering)
```

**Proof**: Cannot form cycle if resources requested in order.

### 2. Deadlock Avoidance

Requires additional information about how resources will be requested.

#### Safe State

A state is safe if the system can allocate resources to each process in some order and still avoid deadlock.

**Safe Sequence**: A sequence <P₁, P₂, ..., Pₙ> where for each Pᵢ:
- Resources that Pᵢ can still request can be satisfied by currently available resources plus resources held by all Pⱼ where j < i

#### Banker's Algorithm

Developed by Edsger Dijkstra, named after the way banks handle cash.

**Data Structures** (n = processes, m = resource types):
- **Available[m]**: Available instances of each resource
- **Max[n][m]**: Maximum demand of each process
- **Allocation[n][m]**: Currently allocated resources
- **Need[n][m]**: Remaining resource need = Max - Allocation

**Safety Algorithm**:

```
1. Work = Available
   Finish[i] = false for all i

2. Find i such that:
   a) Finish[i] = false
   b) Needᵢ ≤ Work
   
   If no such i exists, go to step 4.

3. Work = Work + Allocationᵢ
   Finish[i] = true
   Go to step 2.

4. If Finish[i] = true for all i, 
   then system is in safe state.
```

**Resource Request Algorithm**:

When process Pᵢ requests resources Requestᵢ:

```
1. If Requestᵢ ≤ Needᵢ, go to step 2
   Else, raise error (exceeded maximum claim)

2. If Requestᵢ ≤ Available, go to step 3
   Else, Pᵢ must wait

3. Pretend to allocate:
   Available = Available - Requestᵢ
   Allocationᵢ = Allocationᵢ + Requestᵢ
   Needᵢ = Needᵢ - Requestᵢ

4. Run Safety Algorithm
   If safe → Grant request
   If unsafe → Deny request, restore old state
```

**Example**:

```
5 processes: P0, P1, P2, P3, P4
3 resource types: A (10), B (5), C (7)

Allocation:     Max:           Available:
   A B C        A B C          A B C
P0 0 1 0     P0 7 5 3         3 3 2
P1 2 0 0     P1 3 2 2
P2 3 0 2     P2 9 0 2
P3 2 1 1     P3 2 2 2
P4 0 0 2     P4 4 3 3

Need = Max - Allocation:
   A B C
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1

Safe sequence: <P1, P3, P4, P2, P0>
```

### 3. Deadlock Detection and Recovery

Allow deadlocks to occur, then detect and recover.

#### Detection Algorithm

- **Single instance**: Use wait-for graph (simplified RAG)
  - Detect cycles using DFS: O(n²)

- **Multiple instances**: Use detection algorithm similar to banker's algorithm
  - Run periodically or when CPU utilization drops

#### Recovery Methods

**Process Termination**:
1. Abort all deadlocked processes
2. Abort one process at a time until deadlock cycle is eliminated

**Factors to consider**:
- Priority of process
- Computation time and remaining time
- Resources held
- Resources needed to complete
- Number of processes to terminate

**Resource Preemption**:
1. Select a victim
2. Rollback process to safe state
3. Ensure same process not always picked (starvation)

### 4. Ostrich Algorithm (Ignore the Problem)

Pretend deadlocks never occur. Used when:
- Deadlocks are rare
- Cost of prevention/avoidance/detection is high
- Example: Most operating systems (Windows, Linux) for most resources

## Comparison of Approaches

| Approach | Pros | Cons | Usage |
|----------|------|------|-------|
| Prevention | No deadlocks | Low resource utilization | Critical systems |
| Avoidance | Better utilization than prevention | Requires future knowledge | Known max demands |
| Detection & Recovery | Good utilization | Recovery overhead | Large systems |
| Ignore | No overhead | Deadlocks can occur | Desktop OS |

## GATE Important Points

1. All four Coffman conditions must hold for deadlock
2. Breaking any one condition prevents deadlock
3. Banker's algorithm ensures safe state
4. Safe state does not mean no deadlock is possible in the future; it means deadlock can be avoided
5. Circular wait can be prevented by resource ordering
6. Detection algorithms: Wait-for graph for single instance, modified banker's for multiple
7. Resource allocation graph with cycles indicates potential deadlock

## Practice Problems

**Q1**: If 5 processes need maximum 3 resources each, and there are 10 total resources, can deadlock occur?
**Answer**: Yes. If each process holds 2 resources and requests the 3rd, we have deadlock (5 × 2 = 10).

**Q2**: Minimum resources needed to guarantee no deadlock with n processes each needing max k resources?
**Answer**: n × (k - 1) + 1

**Proof**: Worst case is each process has (k-1) resources. Total = n(k-1). Adding 1 more ensures at least one process can complete.

---

**Reference**: Operating System Concepts (Silberschatz, Galvin, Gagne), 9th Edition
**Chapter**: 7 - Deadlocks
**Pages**: 289-324
