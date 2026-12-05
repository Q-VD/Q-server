# 🎮 PartyGame

**PartyGame** is a multiplayer party game platform designed to bring people together through interactive mini-games, challenges and competitions. Players can join a shared game session using a QR code or a unique game code, while a host manages the session and controls the games.

The platform focuses on real-time interaction, an intuitive user experience and a flexible architecture that makes it easy to add new games and features.

---

## 📋 Project Information

- **Project Name:** PartyGame
- **Project Description:** A real-time multiplayer party game platform.
- **Version:** 6.0.0
- **Author:** Quinten Van Dommelen
- **Repository:** [GitHub Repository](https://github.com/Q-VD/PartyGamePlatform)

---

## ✨ Features

### Multiplayer & Game Sessions
- Support for up to **100 players** in a single game session (target capacity).
- Create and manage multiplayer game sessions.
- Join sessions using a unique game code or QR code.
- Real-time player joining and leaving.
- Player profiles with customizable nicknames, avatars and colors.
- Live synchronization between the host and all connected players.

### Host Management
- Dedicated host interface for managing game sessions.
- Select and launch available mini-games.
- Manage participating players.
- Control game progression.
- Transfer host privileges to another authorized user.
- Only one active host per session, managed through a host lease system.
- Host changes and relevant session updates are communicated to participants.

### Mini-Games & Challenges
- A collection of interactive mini-games and party challenges.
- Modular game architecture to make adding new games easier.
- Support for different game mechanics and scoring systems.
- Centralized game catalog.
- Real-time game state synchronization.

### Scoring & Leaderboards
- Real-time score tracking.
- Dynamic leaderboards.
- Player rankings and competition results.
- Support for game-specific scoring systems.

### User Management & Security
- User authentication with secure password hashing using Argon2.
- Session-based authentication.
- Role-Based Access Control (RBAC).
- Granular permissions for different user roles.
- Protected administrative functionality.

**Supported roles:**
- **Superadmin:** Full platform access, including administrative functions and hosting games.
- **Host:** Manages game sessions and controls gameplay.
- **Player:** Joins sessions and participates in games.
- **Content Manager:** Manages game content and available mini-games.

### User Interface
- Modern, futuristic and colorful interface.
- Responsive design for different screen sizes.
- Separate interfaces for players, hosts and administrators.
- Live updates without requiring page refreshes.
- QR-code-based joining for a quick and accessible experience.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Web Framework | Flask |
| Real-time communication | Flask-SocketIO |
| API | REST API |
| Database | MariaDB |
| ORM | SQLAlchemy |
| Database migrations | Flask-Migrate / Alembic |
| Authentication | Argon2 |
| Authorization | Role-Based Access Control (RBAC) |
| Frontend | HTML, CSS, JavaScript |
| Real-time updates | WebSockets / Socket.IO |

---

## 🏗️ Architecture

PartyGame is built around a modular architecture, separating authentication, session management, user management, administration and gameplay.

The application consists of several main components:

- **Authentication:** Handles login, registration and user sessions.
- **User Management:** Manages users, roles and permissions.
- **Session Management:** Creates, validates and manages multiplayer sessions.
- **Gameplay:** Handles game logic, game states and player interactions.
- **Game Catalog:** Provides a centralized overview of available mini-games.
- **Administration:** Provides administrative controls and platform management.
- **Real-time Communication:** Synchronizes game sessions and player interactions using Socket.IO.

Database changes are managed through migrations to maintain a consistent database structure.

---

## 🔒 Security

Security is an important part of PartyGame.

- Argon2 password hashing.
- Role-Based Access Control (RBAC).
- Protected administrative routes.
- Server-side permission validation.
- Session validation and management.
- Controlled host privileges.
- Database migrations for controlled schema updates.

---

## 🚀 Project Goals

The main goals of PartyGame are:

1. Create an easy-to-use multiplayer party game platform.
2. Allow groups of people to play together in real time.
3. Make joining a game as simple as scanning a QR code.
4. Provide hosts with full control over their game sessions.
5. Build a modular system that supports adding new mini-games.
6. Maintain a secure and reliable user and session management system.
7. Support larger groups of players without compromising the experience.

---

## 📌 Development Status

PartyGame is under active development. The platform is being developed with a focus on modularity, scalability, security and real-time multiplayer functionality.

For more information about the implementation, architecture and development decisions, see the `docs/` directory.

---