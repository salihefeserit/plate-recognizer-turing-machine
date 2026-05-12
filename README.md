# Vehicle License Plate Format Recognizer with Turing Machine

## Table of Contents

- [Problem Definition](#problem-definition)
- [Description of the Recognized Language](#description-of-the-recognized-language)
- [Turing Machine Model](#turing-machine-model)
- [Description of the States](#description-of-the-states)
- [Transition Logic & Table](#transition-logic--table)
- [State Transition Diagram](#state-transition-diagram)
- [Input-Output Examples](#input-output-examples)
- [Execution](#execution)
- [Conclusion and Evaluation](#conclusion-and-evaluation)

## Problem Definition

The objective of this project is to design and implement a Turing Machine simulator that acts as a recognizer for a specific language (format). The program must determine whether a given string is a valid vehicle license plate according to a predefined format. In real-world systems like parking lots or traffic cameras, format validation is an essential step before processing data.

## Description of the Recognized Language

The language $L$ recognized by the Turing Machine consists of all strings that match the exact format:

**`NNLLNNN`**

Where:

- **`N`** represents a Digit ($0-9$).
- **`L`** represents an Uppercase Letter ($A-Z$).


**Constraints & Rules:**

1. The length of the string must be exactly 7 characters.
2. Character positions must exactly be: Digit, Digit, Letter, Letter, Digit, Digit, Digit.
3. Lowercase letters are not accepted.
4. There cannot be any extra characters or missing characters.
5. Missing characters or spaces are invalid.

## Turing Machine Model

The Turing Machine is defined as a 7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{accept}}, q_{\text{reject}})$:

- **State Set ($Q$)**: $Q = \{q_0, q_1, q_2, q_3, q_4, q_5, q_6, q_7, q_{\text{accept}}, q_{\text{reject}}\}$
- **Input Alphabet ($\Sigma$)**: $\Sigma = \{0-9, A-Z\}$
- **Tape Alphabet ($\Gamma$)**: $\Gamma = \{0-9, A-Z, \textunderscore\}$ (where `_` is the blank symbol)
- **Start State**: $q_0$
- **Accept State**: $q_{\text{accept}}$
- **Reject State**: $q_{\text{reject}}$
- **Transition Function ($\delta$)**: Described in Section 5.

## Description of the States

- **$q_0$**: Initial state. Expects the 1st digit.
- **$q_1$**: Expects the 2nd digit.
- **$q_2$**: Expects the 1st uppercase letter.
- **$q_3$**: Expects the 2nd uppercase letter.
- **$q_4$**: Expects the 3rd digit.
- **$q_5$**: Expects the 4th digit.
- **$q_6$**: Expects the 5th digit.
- **$q_7$**: Expects the blank symbol `_` (end of string).
- **$q_{accept}$**: Reached if the entire string follows the exact format.
- **$q_{reject}$**: Reached immediately if an invalid symbol is encountered at any step.

## Transition Logic & Table

The Turing Machine advances from left to right, checking one symbol at a time. The transition function writes the same symbol back to the tape and moves the head to the right (`R`). If an unexpected symbol is read, it jumps to $q_{reject}$.

| Current State | Read Symbol      | Write Symbol | Move Direction | Next State   |
| :------------ | :--------------- | :----------- | :------------: | :----------- |
| $q_0$         | Digit (0-9)      | Same         |       R        | $q_1$        |
| $q_1$         | Digit (0-9)      | Same         |       R        | $q_2$        |
| $q_2$         | Letter (A-Z)     | Same         |       R        | $q_3$        |
| $q_3$         | Letter (A-Z)     | Same         |       R        | $q_4$        |
| $q_4$         | Digit (0-9)      | Same         |       R        | $q_5$        |
| $q_5$         | Digit (0-9)      | Same         |       R        | $q_6$        |
| $q_6$         | Digit (0-9)      | Same         |       R        | $q_7$        |
| $q_7$         | Blank (`_`)      | Same         |       R        | $q_{accept}$ |
| *Any $q_i$*   | *Invalid Symbol* | Same         |       R        | $q_{reject}$ |

## State Transition Diagram

```mermaid

stateDiagram-v2

direction LR

[*] --> q0

q0 --> q1 : N / N, R

q1 --> q2 : N / N, R

q2 --> q3 : L / L, R

q3 --> q4 : L / L, R

q4 --> q5 : N / N, R

q5 --> q6 : N / N, R

q6 --> q7 : N / N, R

q7 --> q_accept : _ / _, R

q0 --> q_reject : L, _ / L, _, R

q1 --> q_reject : L, _ / L, _, R

q2 --> q_reject : N, _ / N, _, R

q3 --> q_reject : N, _ / N, _, R

q4 --> q_reject : L, _ / L, _, R

q5 --> q_reject : L, _ / L, _, R

q6 --> q_reject : L, _ / L, _, R

q7 --> q_reject : N, L / N, L, R

```

> [!note] 
> `N` stands for Digit, `L` stands for Uppercase Letter, `_` stands for Blank)*

## Input-Output Examples

### Valid Inputs (Results in ACCEPT)

1. `55AB123`
2. `34TR456`
3. `06AA789`
4. `34ZZ999`
5. `01BC001`

### Invalid Inputs (Results in REJECT)

1. `5AB123` *(Missing character)*
2. `555AB12` *(Wrong format: 3 digits at start)*
3. `34A1234` *(Missing letter, extra digit)*
4. `AB34123` *(Wrong format: letters first)*
5. `34AB12X` *(Letter at the end instead of digit)*

### Example Step-by-Step Run for "55AB123"

```
Step 0:
  State:        q0
  Read Symbol:  '5'
  Action:       Initial State
  Tape Content: 55AB123_____
                ^
                
------------------------------
Step 1:
  State:        q0
  Read Symbol:  '5'
  Action:       Write same, Move Right -> q1
  Tape Content: 55AB123_____
                 ^

------------------------------

...

------------------------------
Step 8:
  State:        q7
  Read Symbol:  '_'
  Action:       End of string reached -> q_accept
  Tape Content: 55AB123_____
                       ^

------------------------------

Final Result: ACCEPT
========================================
```

## Execution

**Running the Simulator**
To start the interactive simulation and input your own custom license plates, run the main simulator script:

```bash
python turing_machine.py
```

From the interactive menu, you can either enter a license plate manually or run the predefined automated tests.

## Conclusion and Evaluation

The Turing Machine successfully models the recognition of the `NNLLNNN` string format constraint. By rigorously defining states for each symbol position and moving linearly from left to right, the program behaves deterministically. Utilizing a Python class mapping closely to Turing Machine paradigms ensures that all state logic and physical properties (like the tape and moving head) are successfully simulated.
