# RxTrail

A backend that records where every QR-coded medicine pack travels, from manufacturer
to pharmacy, so a batch recall can find every location holding that batch in seconds.

## What this is, and what it isn't

**It is** a learning build of a supply-chain traceability backend, modelled on the
GS1 EPCIS 2.0 standard and inspired by India's Schedule H2 QR-code rule. The rule
requires the label; RxTrail models the movement record that the label makes possible.

**It isn't** a compliance product, connected to any government system, or proof that
a pack is genuine (plain QR codes can be copied). Data comes from a seeded generator.

## Running it locally

    docker compose up -d
    cp .env.example .env
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Then open http://localhost:8000/health