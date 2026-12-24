<p align="center">
  <img src="assets/header.svg" width="100%" alt="$ whoami → vishwa · CSE @ NIT Trichy '28 · dev @ Delta Force. Building Faultline: an AI agent that diagnoses Linux failures, plus a benchmark and a small model trained to fix them. Also building Stillsuit: an eBPF sandbox that catches hijacked npm and PyPI releases." />
</p>

```go
// vishwa.go
package main

type Engineer struct {
	Name      string
	School    string
	Writes    []string
	Exploring []string
}

var vishwa = Engineer{
	Name:      "Vishwa",
	School:    "NIT Trichy · B.Tech CSE '28",
	Writes:    []string{"Go", "Python", "TypeScript", "JavaScript", "Java"},
	Exploring: []string{"LLM agents", "agent evals", "RL post-training", "distributed systems", "eBPF", "supply-chain security"},
}

func (e Engineer) Status() string { return "shipping" }
```

### `$ htop -u vishwa173`

<p align="center">
  <img src="assets/stats.svg" width="100%" alt="Live GitHub stats in an htop-style card, rebuilt daily by a GitHub Action" />
</p>

### `$ ls ~/projects/ai`

| project | what it does | stack |
|---|---|---|
| [**Faultline**](https://github.com/Vishwa173/Faultline) | AI agent that diagnoses broken Linux systems with sandboxed, read-only tools; a benchmark of generated faults graded by the system's own health checks; and Qwen3.5-4B trained on it with SFT and GRPO | `Python` `Podman` `TRL` |
| [**Hybrid Search Engine**](https://github.com/Vishwa173/Enterprise-SearchEngine) | Dense (FAISS) + sparse (BM25) retrieval fused with RRF, reranked by a CrossEncoder | `Python` `FAISS` |

### `$ ls ~/projects/security`

| project | what it does | stack |
|---|---|---|
| [**Stillsuit**](https://github.com/Vishwa173/stillsuit) <sub>🚧 in progress</sub> | Catches hijacked npm and PyPI releases (Shai-Hulud-style worms) by running each new version next to its previous ones in an isolated KVM + Podman lab with honeytoken credentials, tracing exec, file and network syscalls with eBPF and diffing the behaviour | `Go` `eBPF` `Podman` |

### `$ ls ~/projects/systems`

| project | what it does | stack |
|---|---|---|
| [**Atlas**](https://github.com/Vishwa173/Atlas) | Replicated, linearizable key-value store: Raft consensus, an LSM-tree storage engine with a checksummed write-ahead log, and a gRPC API | `Go` `gRPC` |
| [**Multi-Threaded Downloader**](https://github.com/Vishwa173/Multi-Threaded-File-Downloader) | Segmented downloads with adaptive chunk scheduling, worker pools, resumable checkpoints and SHA-256 verification | `Go` |
| [**Timetable Generator**](https://github.com/Vishwa173/20-127-003-111) | Conflict-free university timetables and room assignment using graph colouring | `JavaScript` |

### `$ ls ~/projects/fullstack`

| project | what it does | stack |
|---|---|---|
| [**CampusFlow**](https://github.com/Vishwa173/Campus-Flow) | Campus event discovery with Google OAuth, JWT and Elasticsearch-backed search | `Spring Boot` `React` `MySQL` |
| [**Universal Ticket Booking**](https://github.com/Vishwa173/Universal-Ticket-Booking-System) | Movie, concert and rail booking with real-time seat locking over WebSockets and Razorpay payments | `Node` `React` `PostgreSQL` |
| [**Meet Clone**](https://github.com/Vishwa173/GmeetClone) | Video meeting rooms over WebRTC, with Socket.IO signalling | `React` `WebRTC` `Socket.IO` |
| [**Collaborative Whiteboard**](https://github.com/Vishwa173/CollaborativeWhiteBoard) | Shared canvas that syncs strokes live between users | `Socket.IO` `Express` |
| [**agar.io**](https://github.com/Vishwa173/agar.io) | Multiplayer blob-eating game with a realtime game server | `React` `Socket.IO` `Express` |

### `$ ls ~/projects/games` <sub>· all playable in the browser</sub>

| game | what it is |
|---|---|
| [**Cyberscape**](https://github.com/Vishwa173/Cyberscape) · [▶ play](https://vishwa173.github.io/Cyberscape/) | Top-down stealth game in a procedurally generated cyber-city: dodge surveillance towers, decrypt data shards |
| [**Titan's Circuit**](https://github.com/Vishwa173/Titans-Circuit) · [▶ play](https://vishwa173.github.io/Titans-Circuit/home/) | Two-player strategy on three hexagonal rings, with timers, power-ups and a bot opponent |
| [**Tic-Tac-Toe Bot**](https://github.com/Vishwa173/Tic-Tac-Toe-Bot) · [▶ play](https://vishwa173.github.io/Tic-Tac-Toe-Bot/) | A minimax bot you can't beat |

### `$ git log --author=vishwa @delta`

Contributions to [Delta Force](https://github.com/delta), NIT Trichy's dev club: **Arcadia** backend and frontend, **DForms**, the **Pragyan** campus ambassador portal, **Festember '26** frontend and the **RECAL** scholarship portal.

### `$ which --all`

| | |
|---|---|
| `// languages` | <img src="https://skillicons.dev/icons?i=go,python,java,ts,js,bash" height="40" alt="Go, Python, Java, TypeScript, JavaScript, Bash" /> |
| `// backend & web` | <img src="https://skillicons.dev/icons?i=nodejs,express,spring,react,tailwind,vite" height="40" alt="Node.js, Express, Spring, React, Tailwind, Vite" /> |
| `// data` | <img src="https://skillicons.dev/icons?i=postgres,mysql,elasticsearch" height="40" alt="PostgreSQL, MySQL, Elasticsearch" /> |
| `// ml` | <img src="assets/icons/ml.svg" height="40" alt="PyTorch, Hugging Face (Transformers, TRL, PEFT), vLLM, Ollama" /> |
| `// infra` | <img src="assets/icons/infra.svg" height="40" alt="Docker, Linux, Git, GitHub Actions, Podman" /> |

<p align="center">
  <img src="assets/footer.svg" width="100%" alt="$ exit · process exited with code 0 · thanks for stopping by" />
</p>
