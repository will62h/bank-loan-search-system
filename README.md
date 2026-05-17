# Mortgage Loan Search & Analytics System

A Python-based financial data system that transforms raw mortgage lending records into searchable objects and indexes them with a custom Binary Search Tree (BST) for fast retrieval, structural analysis, and lending pattern discovery.

---

## What This Project Does

This project starts with real U.S. mortgage lending records (HMDA data) from multiple financial institutions.

Instead of analyzing the dataset directly as rows in a spreadsheet, the system:

1. Parses raw loan records into structured Python objects (`Applicant`, `Loan`, `Bank`)
2. Cleans and standardizes financial attributes such as:
   - loan amount
   - property value
   - mortgage interest rate
   - applicant demographics
3. Builds a Binary Search Tree where:

   - each node represents an interest rate
   - each node stores one or more loans sharing that same rate

4. Uses this indexed structure to perform:

   - fast loan lookup
   - recursive tree traversal
   - top-k interest rate retrieval
   - tree height and leaf-node analysis
   - runtime benchmarking against linear search

5. Extends the indexed data for exploratory business analysis, including:

   - interest-rate distribution
   - applicant age patterns
   - demographic structure
   - loan amount ranking within identical rate buckets

---

## Why Use a BST?

Traditional row-by-row searching becomes increasingly inefficient as financial datasets grow.

By indexing loans with a Binary Search Tree:

- lookup becomes significantly faster
- duplicate interest rates are naturally grouped
- recursive structural analysis becomes possible
- ranking and aggregation within interest buckets becomes straightforward

---

## System Architecture

```text
Raw HMDA Mortgage Records
            ↓
      Object Modeling
   (Applicant / Loan / Bank)
            ↓
     Interest-Rate Indexing
       (Custom BST)
            ↓
  Recursive Search & Analysis
            ↓
 Visualization & Benchmarking