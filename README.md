# RouteIQ

A confidence-based router for customer support tickets.

## How It Works
- A fine-tuned DistilBERT model predicts the ticket category and a confidence score.
- High-confidence tickets are handled locally.
- Low-confidence tickets are routed to Gemini (free tier).
- Every routing decision is logged to SQL to measure cost savings.

## Setup & Run
*(To be added once the environment and pipeline are built.)*

## Measured Results
*(Only verified, measured results will be added here.)*