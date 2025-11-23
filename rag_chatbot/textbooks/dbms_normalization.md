# Database Management Systems - Chapter 8: Normalization

## Introduction to Normalization

**Normalization** is the process of organizing the attributes and relations of a relational database to minimize redundancy and dependency.

### Goals of Normalization

1. **Eliminate Redundancy**: Reduce data duplication
2. **Ensure Data Integrity**: Maintain consistency
3. **Simplify Queries**: Make database easier to understand and maintain
4. **Reduce Anomalies**: Prevent insertion, deletion, and update anomalies

## Functional Dependencies

A **functional dependency** (FD) is a relationship between two attributes, typically between a primary key and a non-key attribute.

### Definition

X → Y means "X functionally determines Y"
- For any two tuples t₁ and t₂, if t₁[X] = t₂[X], then t₁[Y] = t₂[Y]
- X determines Y uniquely
- Y is functionally dependent on X

### Examples

In a relation STUDENT(StudentID, Name, DOB, Department):
- StudentID → Name (StudentID determines Name)
- StudentID → DOB
- StudentID → Department
- StudentID → Name, DOB, Department

### Types of Functional Dependencies

1. **Trivial FD**: X → Y where Y ⊆ X
   - Example: {StudentID, Name} → Name

2. **Non-trivial FD**: X → Y where Y ⊄ X
   - Example: StudentID → Name

3. **Completely Non-trivial FD**: X → Y where X ∩ Y = ∅
   - Example: StudentID → Name

### Armstrong's Axioms

**Primary Rules**:

1. **Reflexivity**: If Y ⊆ X, then X → Y
2. **Augmentation**: If X → Y, then XZ → YZ
3. **Transitivity**: If X → Y and Y → Z, then X → Z

**Derived Rules**:

4. **Union**: If X → Y and X → Z, then X → YZ
5. **Decomposition**: If X → YZ, then X → Y and X → Z
6. **Pseudo-transitivity**: If X → Y and WY → Z, then WX → Z

### Closure of Attributes

The closure of a set of attributes X (denoted X⁺) is the set of all attributes that can be functionally determined from X.

**Algorithm to compute X⁺**:

```
1. Result = X
2. Repeat until Result doesn't change:
   For each FD Y → Z in F:
     If Y ⊆ Result, then Result = Result ∪ Z
3. Return Result
```

**Example**:

Given: R(A, B, C, D, E)
FDs: A → BC, CD → E, B → D, E → A

Find (AB)⁺:
- Start: Result = {A, B}
- A → BC: Result = {A, B, C}
- B → D: Result = {A, B, C, D}
- CD → E: Result = {A, B, C, D, E}
- (AB)⁺ = {A, B, C, D, E}

Therefore, AB is a **candidate key** (determines all attributes).

## Keys

### Types of Keys

1. **Super Key**: A set of attributes that uniquely identifies a tuple
2. **Candidate Key**: Minimal super key (no proper subset is a super key)
3. **Primary Key**: Selected candidate key
4. **Alternate Key**: Candidate keys that are not primary keys
5. **Foreign Key**: Attribute referencing primary key of another relation

### Finding Candidate Keys

A set of attributes K is a candidate key if:
1. K⁺ = R (K determines all attributes)
2. No proper subset of K has this property

## Normal Forms

### First Normal Form (1NF)

**Definition**: A relation is in 1NF if:
- All attributes contain only atomic (indivisible) values
- No repeating groups or arrays

**Example of NOT in 1NF**:

```
EMPLOYEE
EmpID | Name    | Phone
101   | John    | 555-1234, 555-5678
102   | Mary    | 555-9999
```

**Converted to 1NF**:

```
EMPLOYEE
EmpID | Name | Phone
101   | John | 555-1234
101   | John | 555-5678
102   | Mary | 555-9999
```

Or alternatively:

```
EMPLOYEE              PHONE
EmpID | Name         EmpID | Phone
101   | John         101   | 555-1234
102   | Mary         101   | 555-5678
                     102   | 555-9999
```

### Second Normal Form (2NF)

**Definition**: A relation is in 2NF if:
1. It is in 1NF
2. No non-prime attribute is partially dependent on any candidate key

**Partial Dependency**: A non-prime attribute depends on part of a candidate key (not the whole key).

**Example of NOT in 2NF**:

```
ENROLLMENT (StudentID, CourseID, StudentName, CourseName, Grade)
Primary Key: (StudentID, CourseID)

FDs:
- StudentID, CourseID → Grade  (full dependency - OK)
- StudentID → StudentName      (partial dependency - PROBLEM)
- CourseID → CourseName        (partial dependency - PROBLEM)
```

**Converted to 2NF**:

```
STUDENT                 COURSE                  ENROLLMENT
StudentID | Name       CourseID | Name         StudentID | CourseID | Grade
101       | John       CS101    | DBMS         101       | CS101    | A
102       | Mary       CS102    | OS           101       | CS102    | B
                                              102       | CS101    | A
```

### Third Normal Form (3NF)

**Definition**: A relation is in 3NF if:
1. It is in 2NF
2. No transitive dependency exists

**Transitive Dependency**: X → Y and Y → Z (where Y is not a candidate key), then X → Z is transitive.

**Example of NOT in 3NF**:

```
EMPLOYEE (EmpID, Name, DeptID, DeptName, DeptLocation)
Primary Key: EmpID

FDs:
- EmpID → Name, DeptID, DeptName, DeptLocation
- DeptID → DeptName, DeptLocation  (transitive dependency)
```

Here: EmpID → DeptID → DeptName (transitive)

**Converted to 3NF**:

```
EMPLOYEE                        DEPARTMENT
EmpID | Name | DeptID          DeptID | DeptName | DeptLocation
101   | John | D1              D1     | Sales    | Building A
102   | Mary | D2              D2     | IT       | Building B
```

### Boyce-Codd Normal Form (BCNF)

**Definition**: A relation is in BCNF if:
- For every non-trivial functional dependency X → Y, X is a super key

**Alternative**: A relation is in BCNF if:
- It is in 3NF
- For every FD X → A, X is a super key (no non-prime attribute determines another attribute)

**BCNF is stricter than 3NF**.

**Example of 3NF but NOT BCNF**:

```
TEACHING (StudentID, Course, Instructor)
Assumptions:
- One instructor per course
- One course can be taught by multiple instructors
- One student can have only one instructor for a course

FDs:
- StudentID, Course → Instructor
- Instructor, StudentID → Course  (PROBLEM: Instructor is not a super key)
```

**Converted to BCNF**:

```
STUDENT_COURSE              INSTRUCTOR_COURSE
StudentID | Instructor     Instructor | Course
101       | Dr. Smith      Dr. Smith  | DBMS
102       | Dr. Jones      Dr. Jones  | OS
```

### Fourth Normal Form (4NF)

**Definition**: A relation is in 4NF if:
- It is in BCNF
- No multi-valued dependencies exist

**Multi-Valued Dependency (MVD)**: X ↠ Y means for a given X value, there is a set of Y values that are independent of other attributes.

**Example**:

```
PERSON_SKILL_LANGUAGE
Person | Skill      | Language
John   | Java       | English
John   | Java       | Spanish
John   | Python     | English
John   | Python     | Spanish
```

Here: Person ↠ Skill (skills independent of languages)
      Person ↠ Language (languages independent of skills)

**Converted to 4NF**:

```
PERSON_SKILL        PERSON_LANGUAGE
Person | Skill      Person | Language
John   | Java       John   | English
John   | Python     John   | Spanish
```

## Decomposition

### Lossless Join Decomposition

A decomposition of R into R₁ and R₂ is lossless if:
- R = R₁ ⋈ R₂ (natural join)
- No spurious tuples are generated

**Condition for Lossless Join**:
- R₁ ∩ R₂ → R₁ or R₁ ∩ R₂ → R₂

### Dependency Preservation

A decomposition preserves dependencies if all original functional dependencies can be checked without joining the relations.

**Important**: 
- Lossless join is MANDATORY
- Dependency preservation is DESIRABLE but not always achievable in BCNF

## Normalization Algorithm

### Algorithm to Convert to 3NF (Lossless and Dependency Preserving):

```
1. Find minimal cover of FDs
2. For each FD X → Y in minimal cover:
   Create relation with attributes XY
3. If no relation contains a candidate key of original relation:
   Create a relation with a candidate key
4. Eliminate redundant relations (if one is subset of another)
```

### Algorithm to Convert to BCNF (Lossless):

```
While there exists relation R not in BCNF:
  Find FD X → Y in R that violates BCNF
  Decompose R into:
    R1 = XY (X and Y)
    R2 = R - (Y - X) (all attributes except those in Y but not in X)
  Replace R with R1 and R2
```

**Note**: BCNF decomposition is always lossless but may not preserve dependencies.

## Summary of Normal Forms

| Normal Form | Requirement | Eliminates |
|-------------|-------------|------------|
| 1NF | Atomic values | Repeating groups |
| 2NF | 1NF + No partial dependency | Partial dependencies |
| 3NF | 2NF + No transitive dependency | Transitive dependencies |
| BCNF | Every determinant is a candidate key | Anomalies (almost all) |
| 4NF | BCNF + No multi-valued dependency | Multi-valued dependencies |

## Denormalization

Sometimes, for **performance reasons**, we intentionally violate normalization:
- Reduce joins
- Improve query performance
- Trade-off: Storage space and potential anomalies

## GATE Important Points

1. Every BCNF relation is in 3NF, but not vice versa
2. A relation can be in 3NF but not in BCNF
3. Lossless join decomposition is mandatory; dependency preservation is desirable
4. BCNF decomposition may not preserve dependencies
5. 3NF decomposition can be both lossless and dependency-preserving
6. To check if X is a candidate key, compute X⁺ and verify X⁺ = R and X is minimal
7. Number of candidate keys can be found by checking attribute closures

## Practice Questions

**Q1**: Given R(A, B, C, D) with FDs {A → B, B → C, C → D}, what is the highest normal form?

**Answer**: 
- Candidate key: A
- A → B → C → D (transitive dependencies)
- Not in 3NF (has transitive dependencies)
- Highest: 2NF

**Q2**: Decompose R(A, B, C, D) with FDs {AB → C, C → D} into BCNF.

**Answer**:
1. C → D violates BCNF (C is not a super key)
2. Decompose: R1(C, D), R2(A, B, C)
3. Check R2: AB → C doesn't violate BCNF (AB is super key of R2)
4. Final: R1(C, D), R2(A, B, C)

---

**Reference**: Database System Concepts (Korth, Silberschatz, Sudarshan), 6th Edition
**Chapter**: 8 - Relational Database Design
**Pages**: 355-410
