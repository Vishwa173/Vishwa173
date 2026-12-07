<p align="center">
  <img src="assets/header.svg" width="100%" alt="$ whoami → vishwa · CSE @ NIT Trichy '28 · dev @ Delta Force. Building atlas: a key-value store in Go, starting from the disk up." />
</p>

```go
// vishwa.go
package main

type Engineer struct {
	Name      string
	School    string
	Club      string
	Writes    []string
	Building  string
	Exploring []string
}

var vishwa = Engineer{
	Name:      "Vishwa",
	School:    "NIT Trichy · B.Tech CSE '28",
	Club:      "Delta Force",
	Writes:    []string{"Go", "Python", "TypeScript", "JavaScript", "Java"},
	Building:  "Atlas: a key-value store in Go, starting with the storage engine",
	Exploring: []string{"storage engines", "distributed systems", "information retrieval", "LLM agents"},
}

func (e Engineer) Status() string { return "shipping" }
```

### `$ htop -u vishwa173`

<p align="center">
  <img src="assets/stats.svg" width="100%" alt="Live GitHub stats in an htop-style card, rebuilt daily by a GitHub Action" />
</p>

### `$ ls ~/projects/systems`

| project | what it does | stack |
|---|---|---|
| [**Atlas**](https://github.com/Vishwa173/Atlas) | Key-value store built from the disk up. Done: write-ahead log with torn-write recovery. Next: memtable, SSTables, compaction | `Go` |
| [**Multi-Threaded Downloader**](https://github.com/Vishwa173/Multi-Threaded-File-Downloader) | Segmented downloads with adaptive chunk scheduling, worker pools, resumable checkpoints and SHA-256 verification | `Go` |
| [**Hybrid Search Engine**](https://github.com/Vishwa173/Enterprise-SearchEngine) | Dense (FAISS) + sparse (BM25) retrieval fused with RRF, reranked by a CrossEncoder | `Python` `FAISS` |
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
| `// infra` | <img src="https://skillicons.dev/icons?i=docker,linux,git,githubactions" height="40" alt="Docker, Linux, Git, GitHub Actions" /> |

<p align="center">
  <img src="assets/footer.svg" width="100%" alt="$ exit · process exited with code 0 · thanks for stopping by" />
</p>
