# SolanaLM: Decentralized AI Network on Solana

> **Experimental (v0.1.x).** SolanaLM is a reference implementation, not a running
> network. Payments are simulated by default, there is no on-chain program yet, and
> APIs and schemas may change between releases. See [Status](#status) for what works
> today. Issues and PRs welcome.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CI](https://github.com/cryptuon/solanalm/actions/workflows/ci.yml/badge.svg)](https://github.com/cryptuon/solanalm/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Poetry](https://img.shields.io/badge/dependency-poetry-blue)](https://python-poetry.org/)

**[🌐 Site](https://solanalm.cryptuon.com/) · [📚 Docs](https://docs.cryptuon.com/solanalm/) · [🗺️ Roadmap](ROADMAP.md) · [🔬 Cryptuon Research](https://github.com/cryptuon)**

**Experimental OpenAI-compatible LLM inference network on Solana with per-request SOL payments and federated learning.** SolanaLM routes OpenAI-style requests from a FastAPI gateway to registered inference nodes (local Transformers / llama.cpp, or proxied OpenAI / Anthropic), and meters each request for payment in SOL. The design goal is that GPU operators earn SOL for serving inference and for contributing to federated training rounds, while developers point an existing OpenAI client at the gateway with a base-URL change. Today payments run in simulation mode and federated rounds are simulated in-process; see [Status](#status).

It targets the overlap of two 2026 trends: **DePIN GPU compute** (idle hardware looking for paid work) and **machine-payable, eventually verifiable AI inference**. See [Why this matters in 2026](#why-this-matters-in-2026) and the [ROADMAP](ROADMAP.md).

## Status

| Area | State today |
|---|---|
| Gateway + OpenAI-compatible `/v1/chat/completions`, `/v1/completions` | Works; routes to registered nodes |
| Inference nodes: Transformers, llama.cpp; proxy to OpenAI / Anthropic | Works (llama.cpp optional install) |
| Node registry, health checks, reputation scoring | Works, in-memory |
| SOL payments | **Simulated** by default. The real-transfer path needs an update for current solana-py ([#3](https://github.com/cryptuon/solanalm/issues/3)) and payer authentication ([#4](https://github.com/cryptuon/solanalm/issues/4)) |
| On-chain program (escrow, audit trail) | **Planned**; nothing is deployed |
| Federated learning | Aggregation algorithms (FedAvg, FedProx, FedAdam, SCAFFOLD) run in-process; the coordinator **simulates** node updates ([#8](https://github.com/cryptuon/solanalm/issues/8)) |
| Private inference (onion routing, payment mixing) | **Experimental stub** ([#5](https://github.com/cryptuon/solanalm/issues/5), [RFC](https://github.com/cryptuon/solanalm/discussions/2)) |
| Packaging (`poetry install`, `solanalm_client` import) | Needs work ([#7](https://github.com/cryptuon/solanalm/issues/7)) |

**Token:** none exists, and this repo contains no token code. Whether SolanaLM ever has a token is for the community to decide by consensus; any token would be earned, never sold.

- **Docs:** <https://docs.cryptuon.com/solanalm/>
- **Marketing:** <https://solanalm.cryptuon.com/>
- **Roadmap:** [ROADMAP.md](ROADMAP.md)
- **Repo:** <https://github.com/cryptuon/solanalm>

## Quick Start

```bash
# Clone and setup
git clone https://github.com/cryptuon/solanalm.git
cd solanalm && poetry install && poetry shell

# Start development environment
python scripts/quick_start.py

# Test the system
python scripts/test_end_to_end.py
```

## Why this matters in 2026

The relevant question is no longer "can inference be decentralized" — it's "who pays for
it, and can they trust the result." SolanaLM is built around two converging trends:

- **The agent economy needs machine-payable inference.** Autonomous agents make more
  inference calls than humans, at thinner margins, and increasingly hold their own
  wallets. Monthly invoices and seat licenses don't fit; **per-request micropayments**
  do. Solana's sub-second block times and sub-cent base fees make settling payment per call
  economically real instead of a rounding error swallowed by gas. The intended flow: point
  an OpenAI SDK at the gateway and an agent pays as it goes (today the wallet is passed as
  the API key and payment is simulated; how callers should really pay is open in
  [this RFC](https://github.com/cryptuon/solanalm/discussions/1)).

- **DePIN GPU compute needs a serving layer, not just a marketplace.** Idle GPUs are
  abundant; a working, monetized, OpenAI-compatible serving stack on top of them is not.
  SolanaLM nodes are containers that phone home to a registry, so they drop straight onto
  the cheapest inference-capable hardware — DePIN networks (io.net, Akash, Render,
  Nosana) or marketplace/spot GPUs (Vast.ai, RunPod) — and turn idle cycles into SOL.

- **Payable first, verifiable next.** Settlement and an on-chain audit trail are the
  first milestone (not built yet). The [roadmap](ROADMAP.md) then moves from "trust the
  operator" toward **verifiable inference**: signed attestation of which model produced
  a result, sampled re-execution, and (as research matures) cryptographic proofs, so a
  paying agent can check what it bought.

Honest framing: SolanaLM is early software (v0.1.x). It's a reference implementation
of this direction; the settlement, metering, reputation, and
verification work needed to make it a network strangers pay to use is tracked in the
**[production-viability checklist](ROADMAP.md#production-viability-checklist)**, alongside
the **[cheapest path to production](ROADMAP.md#cheapest-path-to-production)**.

## Key Features

### Multi-Backend AI Inference
- **Local Models**: PyTorch / Transformers, llama.cpp integration
- **API Proxies**: OpenAI and Anthropic via proxy nodes; Ollama via the enhanced node backend (Cohere is configured but not implemented)
- **Unified Interface**: Single API for all backends
- **Routing**: Node discovery and score-based node selection

### Federated Learning
- **Algorithms**: FedAvg, FedProx, FedAdam, SCAFFOLD
- **Noise-added aggregation**: Gaussian noise on aggregated weights (no formal differential-privacy accounting yet)
- **Non-IID Data**: Handles heterogeneous data distributions
- **Byzantine filtering**: Outlier updates excluded before aggregation
- **Status**: rounds are coordinated in-process with simulated node updates ([#8](https://github.com/cryptuon/solanalm/issues/8))

### Security
- **Auth**: JWT, API keys, Solana wallet signatures
- **Rate Limiting**: Configurable per-user and per-endpoint limits
- **Input Sanitization**: XSS and injection attack prevention
- **Audit Logging**: Comprehensive security event tracking

### Real-Time Monitoring
- **Live Dashboard**: WebSocket-based admin interface
- **Prometheus Metrics**: Industry-standard monitoring integration
- **Health Checks**: Automated system health monitoring
- **Performance Analytics**: Request tracing and performance insights

### Deployment
- **Docker Compose**: Gateway, nodes, PostgreSQL and Redis
- **Kubernetes**: Manifests generated by `deployment/orchestrator.py` (no Helm chart yet)

## System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Client SDKs   │    │   Gateway API    │    │  Admin Dashboard│
│  Python/OpenAI  │◄──►│  Load Balancer   │◄──►│  Real-time UI   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                        ┌───────┴───────┐
                        │  Node Registry │
                        └───────┬───────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
┌───────▼────────┐    ┌─────────▼────────┐    ┌────────▼────────┐
│ Inference Nodes │    │ Training Nodes   │    │  Proxy Nodes    │
│ • PyTorch       │    │ • Federated FL   │    │ • OpenAI API    │
│ • llama.cpp     │    │ • Privacy FL     │    │ • Anthropic     │
│ • Transformers  │    │ • Model Training │    │ • Cohere        │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Installation & Setup

### Prerequisites
- **Python**: 3.12+ with Poetry for dependency management
- **Hardware**: 8 GB RAM minimum (16 GB+ recommended)
- **GPU**: Optional but recommended for local inference
- **Solana**: Wallet for testnet / mainnet integration

### Development Setup
```bash
# 1. Install dependencies
poetry install && poetry shell
python scripts/verify_setup.py

# 2. Configure environment
cp .env.example .env
# Edit .env with your settings

# 3. Start components
python scripts/run_gateway.py                    # Terminal 1
python scripts/run_node.py --type inference      # Terminal 2
python scripts/run_node.py --type training       # Terminal 3

# 4. Access services
# Gateway API:     http://localhost:8001
# Admin Dashboard: http://localhost:8080
# Node Health:     http://localhost:8100/health
```

### Docker Deployment
```bash
# Start full stack
docker-compose up -d

# Scale nodes
docker-compose up -d --scale inference-node=3

# View logs
docker-compose logs -f gateway
```

### Kubernetes Deployment
```bash
# Generate manifests
python deployment/orchestrator.py --target kubernetes --replicas 3

# Deploy to cluster
kubectl apply -f k8s-manifests/

# Monitor deployment
kubectl get pods -n solanalm
```

## Usage Examples

### Python SDK

> The SDK lives in `client/python/` and is not yet importable as `solanalm_client`
> after install; see [#7](https://github.com/cryptuon/solanalm/issues/7). Run examples
> from the repo root with `client/python` on `PYTHONPATH` for now.

```python
import asyncio
from solanalm_client import SolanaLMClient

async def main():
    async with SolanaLMClient("http://localhost:8001") as client:
        # Standard inference
        response = await client.inference(
            model="microsoft/DialoGPT-small",
            prompt="Explain quantum computing",
            wallet_address="your-wallet-address",
        )
        print(f"Response: {response.response}")
        print(f"Cost: {response.cost_sol} SOL")

        # Private inference with onion routing
        private_response = await client.private_inference(
            model="microsoft/DialoGPT-small",
            prompt="Sensitive business query",
            wallet_address="your-wallet-address",
            circuit_length=3,  # 3-hop privacy circuit
        )

        # Join federated learning
        await client.join_training_round(
            model_name="custom-model",
            training_data=your_data,
            wallet_address="your-wallet-address",
        )

asyncio.run(main())
```

### OpenAI API Compatibility
```python
from solanalm_client import OpenAICompatibleClient

client = OpenAICompatibleClient(
    base_url="http://localhost:8001/v1",
    api_key="your-solana-wallet-address",  # Use wallet as API key
)

response = client.chat.completions.create(
    model="microsoft/DialoGPT-small",
    messages=[{"role": "user", "content": "Hello!"}],
    temperature=0.7,
)

print(response.choices[0].message.content)
```

### Advanced Federated Learning
```python
from core.training.advanced_algorithms import (
    AdvancedFederatedLearningManager, FLAlgorithm,
)

# Initialize FL manager with SCAFFOLD algorithm
fl_manager = AdvancedFederatedLearningManager(FLAlgorithm.SCAFFOLD)

# Configure heterogeneous clients
client_configs = {
    "client-1": {"local_epochs": 3, "learning_rate": 0.01, "data_size": 1000},
    "client-2": {"local_epochs": 2, "learning_rate": 0.005, "data_size": 500},
}

# Run federated learning round
result = fl_manager.run_federated_round(
    participating_clients=["client-1", "client-2", "client-3"],
    client_configs=client_configs,
)

print(f"Round completed: Loss={result.global_loss:.4f}")
```

## Configuration

### Environment Variables
```bash
# Network Configuration
SOLANA_NETWORK=devnet|testnet|mainnet-beta
SOLANA_RPC_URL=https://api.devnet.solana.com
GATEWAY_HOST=localhost
GATEWAY_PORT=8001

# Security
JWT_SECRET=your-secret-key
API_KEY_SECRET=your-api-secret
RATE_LIMIT_PER_MINUTE=100

# Database (Production)
DATABASE_URL=postgresql://user:pass@host:5432/solanalm
REDIS_URL=redis://localhost:6379

# External APIs (Optional)
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
COHERE_API_KEY=your-cohere-key
```

### Node Configuration
```python
from core.nodes.inference.enhanced_node import EnhancedInferenceNode, ModelBackend

node = EnhancedInferenceNode(
    node_id="my-node",
    wallet_address="wallet-address",
    gateway_url="http://localhost:8001",
    backend=ModelBackend.LLAMA_CPP,  # or TRANSFORMERS, OPENAI_API, etc.
    model_name="llama-2-7b-chat",
    port=8100,
)
```

## Monitoring & Observability

### Metrics Dashboard
Access the real-time dashboard at `http://localhost:8080`:
- **Network Overview**: Active nodes, request throughput, success rates
- **Federated Learning**: Training progress, convergence metrics
- **Node Performance**: Resource utilization, response times
- **Financial**: SOL earnings, transaction costs

### Prometheus Integration
```bash
# Scrape metrics
curl http://localhost:8001/metrics/prometheus

# Example metrics
solanalm_requests_total{node_type="inference"} 1500
solanalm_response_time_seconds{quantile="0.95"} 0.234
solanalm_training_rounds_total 25
```

### Health Checks
```bash
# System health
curl http://localhost:8001/health

# Node health
curl http://localhost:8100/health

# Training status
curl http://localhost:8001/training/status
```

## Testing

```bash
# What CI runs (see AGENTS.md); tests need no network or real Solana RPC
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements-ci.txt
python -m pytest -q

# Specific areas
python -m pytest tests/test_federation.py -v        # Federated learning
python -m pytest tests/test_integration.py -v       # Registry, payments (simulated), config
python -m pytest tests/test_openai_compat.py -v     # OpenAI-compatible API
python -m pytest tests/test_key_storage.py -v       # Treasury key storage

# End-to-end (manual; needs a running gateway)
python scripts/test_end_to_end.py
```

## Deployment Options

### Local Development
- **Quick Start**: Single command deployment with `python scripts/quick_start.py`
- **Manual Setup**: Individual component control for development
- **Simulated Payments**: No real SOL required for testing

### Docker Compose
- **Full Stack**: All components with dependencies (PostgreSQL, Redis)
- **Scalable**: Easy horizontal scaling of inference / training nodes
- **Persistent Storage**: Model caching and database persistence

### Kubernetes
- **Manifests**: Generated by `deployment/orchestrator.py --target kubernetes`
- **Helm chart**: Not yet available

## Economic Model

Designed for the agent economy: pay per request, settle on-chain, meter in aggregate.
Callers (increasingly autonomous agents with their own wallets) fund a session and pay
as work completes; operators earn SOL on every served request. For how per-request
settlement is kept cheap and how the metering hardens toward production, see the
[cheapest path to production](ROADMAP.md#cheapest-path-to-production) and the
[payment settlement and metering](ROADMAP.md#payment-settlement-and-metering) checklist.

### Dual Revenue Streams
1. **Inference Revenue**: Earn SOL for processing inference requests
2. **Training Revenue**: Earn SOL for participating in FL rounds

### Pricing (design; static per-node configuration today)
- **Per-node pricing**: Each node declares per-request and per-token prices
- **Planned**: Reputation-weighted and demand-based pricing, quality bonuses

### Cost Structure
```python
# Example pricing (configurable)
INFERENCE_COST_PER_TOKEN = 0.000001  # SOL
TRAINING_COST_PER_SAMPLE = 0.00001   # SOL
NETWORK_FEE_PERCENTAGE = 0.05        # 5% network fee
```

## Privacy & Security

### Privacy Features (experimental; do not rely on them)
- **Onion Routing**: Multi-hop encrypted circuit prototype; the exit node currently returns a canned response ([#5](https://github.com/cryptuon/solanalm/issues/5))
- **FL noise**: Gaussian noise on aggregated weights, without formal privacy accounting
- **Payment obfuscation**: In-memory prototype only; nothing is mixed on-chain
- Whether to keep this layer is open: [RFC](https://github.com/cryptuon/solanalm/discussions/2)

### Security Measures
- **Input Sanitization**: XSS and injection prevention
- **Rate Limiting**: DDoS and abuse protection
- **Authentication**: Multi-factor auth options
- **Audit Logging**: Security event logging

## Documentation

The canonical documentation lives at <https://docs.cryptuon.com/solanalm/>
(sources under [`documentation/docs/`](documentation/docs/)). Highlights:

- [Getting Started](https://docs.cryptuon.com/solanalm/getting-started/installation/)
- [Python SDK](https://docs.cryptuon.com/solanalm/guides/python-sdk/)
- [Running Nodes](https://docs.cryptuon.com/solanalm/guides/running-nodes/)
- [Federated Learning](https://docs.cryptuon.com/solanalm/guides/federated-learning/)
- [Privacy Features](https://docs.cryptuon.com/solanalm/guides/privacy/)
- [Gateway API](https://docs.cryptuon.com/solanalm/api/gateway/)
- [Architecture Overview](https://docs.cryptuon.com/solanalm/architecture/overview/)
- [Deployment](https://docs.cryptuon.com/solanalm/deployment/docker/)

Direction and milestones: [ROADMAP.md](ROADMAP.md) — vision, the
[cheapest path to production](ROADMAP.md#cheapest-path-to-production), and the
production-viability checklist (verification, settlement, reputation, availability, API
stability).

Marketing site: <https://solanalm.cryptuon.com/>

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and
[AGENTS.md](AGENTS.md); open work is on the
[roadmap board](https://github.com/orgs/cryptuon/projects/1), and issues labelled
`good first issue` or `agent-ready` are scoped with file pointers. The basic workflow:

```bash
# Setup
git clone https://github.com/cryptuon/solanalm.git
cd solanalm && poetry install && poetry shell

# Feature branch
git checkout -b feature/amazing-feature

# Lint + test (what CI runs)
flake8 . --exclude .venv,frontend,documentation --select=E9,F63,F7,F82
python -m pytest -q

# PR
git push origin feature/amazing-feature
```

Please open an [issue](https://github.com/cryptuon/solanalm/issues) to discuss
larger changes before sending a pull request.

## Contributors

Thanks to everyone who has contributed. Pick an issue labelled [`good first issue`](https://github.com/cryptuon/solanalm/issues?q=is%3Aopen+label%3A%22good+first+issue%22)
or browse the [roadmap board](https://github.com/orgs/cryptuon/projects/1) to join them.

[![Contributors](https://contrib.rocks/image?repo=cryptuon/solanalm)](https://github.com/cryptuon/solanalm/graphs/contributors)

See the [org-wide contributors wall](https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md).

## License

Licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Acknowledgments

- **Solana Foundation** — blockchain infrastructure
- **Hugging Face** — model hosting and Transformers
- **PyTorch** — federated learning primitives
- **FastAPI** — API framework

## Support

- **Documentation**: <https://docs.cryptuon.com/solanalm/>
- **Issues**: <https://github.com/cryptuon/solanalm/issues>
- **Discussions**: <https://github.com/cryptuon/solanalm/discussions>

---

## Part of Cryptuon Research

`solanalm` is one of [20 open-source blockchain-infrastructure projects](https://www.cryptuon.com/projects) from **[Cryptuon Research](https://www.cryptuon.com)** — blockchain theory, shipped as protocols.

**Related projects:** [Mentat](https://mentat.cryptuon.com/) · [DFPN](https://dfpn.cryptuon.com/) · [SolanaVault](https://solanavault.cryptuon.com/)

Docs: [docs.cryptuon.com/solanalm](https://docs.cryptuon.com/solanalm/) · Contact: [contact@cryptuon.com](mailto:contact@cryptuon.com)
