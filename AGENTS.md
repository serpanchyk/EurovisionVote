Create a web application called “EuroVote 2026 Party”.

Goal:
Build a pure JavaScript Single Page Application where friends can vote together for the Eurovision 2026 Grand Final winner in real time.

The app should be deployed to AWS using the least expensive practical setup. Users should open the same deployed website from their own devices and join one shared global voting session.

No Wi-Fi requirement.
No room code requirement for MVP.
Everyone who opens the deployed app joins the same active voting session.

Important:
This project must satisfy the Web Development and Web Design Spring 2020 client-server interaction requirements:
- Pure JavaScript only on the frontend.
- No jQuery.
- No frontend frameworks.
- Use window.fetch for REST API calls.
- SPA must communicate with the backend through a REST interface.
- Data exchange must be JSON.
- Use at least 3 REST API endpoints.
- Add WebSocket functionality for real-time updates.
- Initialize the project as an npm project.
- Code must pass ESLint.
- No console errors.
- No unnecessary console logs.
- No commented-out code.
- Loading speed must be under 4 seconds.
- Support at least 2 modern browsers.
- Keep the code clean, modular, and maintainable.

Backend:
Use Python FastAPI.

Application concept:
The app is a Eurovision 2026 party voting system.

Main user flow:
1. User opens the deployed website.
2. User enters a display name.
3. User joins the shared voting session.
4. The first joined user becomes the host.
5. Other users become regular participants.
6. The host can start the voting session.
7. Every participant can vote for one Eurovision 2026 finalist.
8. Users can change their vote before voting closes.
9. Live results update for everyone using WebSocket.
10. The host can close voting.
11. The app shows the final group prediction ranking.

There should be only one active voting session for the MVP.

Frontend requirements:
Use pure HTML, SCSS/CSS, and JavaScript modules.

Suggested frontend structure:
frontend/
├── public/
│   └── index.html
├── src/
│   ├── api/
│   │   ├── session-api.js
│   │   ├── users-api.js
│   │   └── contestants-api.js
│   ├── websocket/
│   │   └── voting-socket.js
│   ├── components/
│   │   ├── notification.js
│   │   ├── modal.js
│   │   ├── contestant-card.js
│   │   ├── results-chart.js
│   │   └── user-list.js
│   ├── pages/
│   │   ├── home-page.js
│   │   ├── lobby-page.js
│   │   ├── voting-page.js
│   │   ├── results-page.js
│   │   ├── users-page.js
│   │   └── user-details-page.js
│   ├── router/
│   │   └── router.js
│   ├── services/
│   │   ├── app-state.js
│   │   └── validation-service.js
│   ├── utils/
│   │   ├── dom.js
│   │   └── constants.js
│   ├── styles/
│   │   ├── main.scss
│   │   ├── variables.scss
│   │   ├── mixins.scss
│   │   └── components.scss
│   └── main.js
├── package.json
└── .eslintrc.json

Backend structure:
backend/
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── storage.py
│   ├── routers/
│   │   ├── session.py
│   │   ├── users.py
│   │   └── contestants.py
│   └── websocket/
│       └── manager.py
└── requirements.txt

Eurovision 2026 Grand Final contestants:
Use this fixed contestant data in the backend.

[
    {
        "id": "denmark",
        "runningOrder": 1,
        "country": "Denmark",
        "artist": "Søren Torpegaard Lund",
        "song": "Før Vi Går Hjem"
    },
    {
        "id": "germany",
        "runningOrder": 2,
        "country": "Germany",
        "artist": "Sarah Engels",
        "song": "Fire"
    },
    {
        "id": "israel",
        "runningOrder": 3,
        "country": "Israel",
        "artist": "Noam Bettan",
        "song": "Michelle"
    },
    {
        "id": "belgium",
        "runningOrder": 4,
        "country": "Belgium",
        "artist": "ESSYLA",
        "song": "Dancing on the Ice"
    },
    {
        "id": "albania",
        "runningOrder": 5,
        "country": "Albania",
        "artist": "Alis",
        "song": "Nân"
    },
    {
        "id": "greece",
        "runningOrder": 6,
        "country": "Greece",
        "artist": "Akylas",
        "song": "Ferto"
    },
    {
        "id": "ukraine",
        "runningOrder": 7,
        "country": "Ukraine",
        "artist": "LELÉKA",
        "song": "Ridnym"
    },
    {
        "id": "australia",
        "runningOrder": 8,
        "country": "Australia",
        "artist": "Delta Goodrem",
        "song": "Eclipse"
    },
    {
        "id": "serbia",
        "runningOrder": 9,
        "country": "Serbia",
        "artist": "LAVINA",
        "song": "Kraj Mene"
    },
    {
        "id": "malta",
        "runningOrder": 10,
        "country": "Malta",
        "artist": "AIDAN",
        "song": "Bella"
    },
    {
        "id": "czechia",
        "runningOrder": 11,
        "country": "Czechia",
        "artist": "Daniel Zizka",
        "song": "CROSSROADS"
    },
    {
        "id": "bulgaria",
        "runningOrder": 12,
        "country": "Bulgaria",
        "artist": "DARA",
        "song": "Bangaranga"
    },
    {
        "id": "croatia",
        "runningOrder": 13,
        "country": "Croatia",
        "artist": "LELEK",
        "song": "Andromeda"
    },
    {
        "id": "united-kingdom",
        "runningOrder": 14,
        "country": "United Kingdom",
        "artist": "LOOK MUM NO COMPUTER",
        "song": "Eins, Zwei, Drei"
    },
    {
        "id": "france",
        "runningOrder": 15,
        "country": "France",
        "artist": "Monroe",
        "song": "Regarde !"
    },
    {
        "id": "moldova",
        "runningOrder": 16,
        "country": "Moldova",
        "artist": "Satoshi",
        "song": "Viva, Moldova!"
    },
    {
        "id": "finland",
        "runningOrder": 17,
        "country": "Finland",
        "artist": "Linda Lampenius x Pete Parkkonen",
        "song": "Liekinheitin"
    },
    {
        "id": "poland",
        "runningOrder": 18,
        "country": "Poland",
        "artist": "ALICJA",
        "song": "Pray"
    },
    {
        "id": "lithuania",
        "runningOrder": 19,
        "country": "Lithuania",
        "artist": "Lion Ceccah",
        "song": "Sólo Quiero Más"
    },
    {
        "id": "sweden",
        "runningOrder": 20,
        "country": "Sweden",
        "artist": "FELICIA",
        "song": "My System"
    },
    {
        "id": "cyprus",
        "runningOrder": 21,
        "country": "Cyprus",
        "artist": "Antigoni",
        "song": "JALLA"
    },
    {
        "id": "italy",
        "runningOrder": 22,
        "country": "Italy",
        "artist": "Sal Da Vinci",
        "song": "Per Sempre Sì"
    },
    {
        "id": "norway",
        "runningOrder": 23,
        "country": "Norway",
        "artist": "JONAS LOVV",
        "song": "YA YA YA"
    },
    {
        "id": "romania",
        "runningOrder": 24,
        "country": "Romania",
        "artist": "Alexandra Căpitănescu",
        "song": "Choke Me"
    },
    {
        "id": "austria",
        "runningOrder": 25,
        "country": "Austria",
        "artist": "COSMÓ",
        "song": "Tanzschein"
    }
]

REST API endpoints:
Implement at least these endpoints.

1. GET /api/contestants
Returns the fixed list of Eurovision 2026 Grand Final contestants.

Response example:
{
    "contestants": [
        {
            "id": "ukraine",
            "runningOrder": 7,
            "country": "Ukraine",
            "artist": "LELÉKA",
            "song": "Ridnym"
        }
    ]
}

2. GET /api/session
Returns the current shared voting session state.

Response:
{
    "status": "waiting",
    "hostId": "user_123",
    "users": [],
    "votes": {},
    "results": []
}

Possible session statuses:
- waiting
- voting
- closed

3. POST /api/session/join
Adds a user to the shared voting session.

Request:
{
    "displayName": "Maria"
}

Response for first user:
{
    "userId": "user_123",
    "displayName": "Maria",
    "role": "host"
}

Response for later users:
{
    "userId": "user_456",
    "displayName": "Anton",
    "role": "regular"
}

4. POST /api/session/start
Host starts voting.

Request:
{
    "hostId": "user_123"
}

Response:
{
    "status": "voting"
}

5. POST /api/session/vote
Submits or changes a user vote.

Request:
{
    "userId": "user_456",
    "contestantId": "ukraine"
}

Response:
{
    "success": true
}

6. POST /api/session/close
Host closes voting.

Request:
{
    "hostId": "user_123"
}

Response:
{
    "status": "closed"
}

7. POST /api/session/reset
Host resets the session.

Request:
{
    "hostId": "user_123"
}

Response:
{
    "status": "waiting",
    "users": [],
    "votes": {},
    "results": []
}

8. GET /api/session/results
Returns current voting results.

Response:
{
    "results": [
        {
            "contestantId": "ukraine",
            "country": "Ukraine",
            "artist": "LELÉKA",
            "song": "Ridnym",
            "votes": 4
        }
    ]
}

WebSocket:
Implement WebSocket endpoint:

/ws/session?userId={userId}

Use WebSocket for live synchronization between all users.

WebSocket events from server to clients:
- user_joined
- user_left
- session_started
- vote_submitted
- results_updated
- session_closed
- session_reset
- error

Example WebSocket message:
{
    "type": "results_updated",
    "payload": {
        "results": [
            {
                "contestantId": "ukraine",
                "country": "Ukraine",
                "artist": "LELÉKA",
                "song": "Ridnym",
                "votes": 4
            }
        ]
    }
}

Frontend pages:

1. Home page
- App title.
- Short explanation.
- Display name input.
- “Join Voting Party” button.
- Show short instruction:
  “Join the shared Eurovision 2026 voting session and vote live with friends.”

2. Lobby page
- Shows connected users in real time.
- Shows who is the host.
- Host has “Start Voting” button.
- Regular users see “Waiting for host”.
- Show connection status.

3. Voting page
- Shows all 25 Eurovision 2026 Grand Final contestant cards.
- Each card has:
  - running order
  - country
  - artist
  - song
  - vote button
- User can vote once but can change their vote before voting is closed.
- Current live results are visible.
- Results update through WebSocket.
- Highlight the user’s selected contestant.

4. Results page
- Final ranking.
- Winner highlighted.
- Vote counts.
- Percentage of votes.
- Option for host to reset session.

5. Users page
- Show users with two roles:
  - Admin
  - Regular
- Admin can create, edit, and delete users.
- Regular users can only view basic information.

6. User details page
- Shows selected user information.
- Shows role.
- Shows participation information.

User management:
Add simple user management to satisfy project requirements:
- Login screen can be simplified as entering a display name.
- Logout clears local app state.
- Admin and Regular user roles must exist.
- Create user dialog must include:
  - Username
  - Password
  - Confirm password
  - Role
  - OK button
  - Cancel button
- Add edit user screen.
- Add delete user functionality.
- Add validation errors.
- Add error notifications.

State:
Use in-memory storage on backend for MVP.
No database is required.
Keep the storage layer separated so database support can be added later.

Validation:
Frontend and backend must validate:
- Empty display name.
- Duplicate display names in the active session.
- Voting before session starts.
- Voting after session is closed.
- Non-host trying to start voting.
- Non-host trying to close voting.
- Non-host trying to reset voting.
- Invalid contestant ID.
- Password and confirm password mismatch in create user dialog.

Design:
Create a responsive Eurovision-inspired party UI with a bright musical stage-show style:
- Use deep blue, purple, pink, gold, and white as the main visual palette.
- Use gradients, glowing accents, rounded cards, and soft shadows.
- Make the interface feel like a Eurovision watch party without copying official Eurovision branding.
- Mobile-friendly.
- Works well on desktop and phone.
- Voting cards should be readable.
- Results should be visually clear.
- Current winner should be highlighted with a gold or spotlight-style visual effect.
- Connected users should be visible in the lobby.
- Final results screen should feel celebratory.

Eurovision-inspired visual style:
The website must use a bright Eurovision-style visual identity.

Design direction:
- Use a festive, music-show-inspired color palette.
- Main colors should include deep blue, purple, pink, gold, and white.
- Use gradients for hero sections, cards, buttons, and result highlights.
- Use glowing accents carefully to creaDEte a stage/light-show feeling.
- Use rounded cards and soft shadows.
- Use animated hover effects for buttons and contestant cards.
- Use visual elements inspired by music, voting, lights, stage screens, stars, and scoreboards.
- The current leading contestant should be highlighted with a stronger gold or spotlight-style effect.
- The final winner screen should feel celebratory.
- use country flags emojis

Suggested CSS variables:
--color-deep-blue: #15145f;
--color-purple: #5b2be0;
--color-pink: #ff4ecd;
--color-gold: #ffd166;
--color-white: #ffffff;
--color-dark: #101020;

AWS deployment requirement:
The application should be deployable to AWS using the least expensive practical setup.

Preferred deployment architecture:
- Use one small AWS server instance.
- The backend should be FastAPI.
- The frontend should be served as static files by the FastAPI backend.
- REST API and WebSocket should run on the same backend server.
- Do not use a separate database for MVP.
- Use in-memory storage for users, session state, votes, and results.
- Do not use AWS RDS.
- Do not use Elastic Load Balancer.
- Do not use Kubernetes, ECS, or EKS.
- Do not use API Gateway unless absolutely necessary.
- Keep the infrastructure minimal and cheap.

Recommended AWS options:
1. EC2 small/free-tier-compatible instance if available.
2. Amazon Lightsail small Linux instance if predictable pricing is preferred.

The deployed app should be accessible through a public URL or public IP address, for example:
http://SERVER_PUBLIC_IP

All users should connect to the same deployed app from their own devices.
No Wi-Fi requirement.
No room code requirement for MVP.
Everyone who opens the website joins the same global voting session.

Backend run command example:
uvicorn app.main:app --host 0.0.0.0 --port 8000

Frontend API requests:
Use relative URLs, not hardcoded localhost.

Correct:
fetch("/api/session")

Wrong:
fetch("http://localhost:8000/api/session")

Frontend WebSocket connection:
Build the WebSocket URL dynamically from the current host.

Example:
const protocol = window.location.protocol === "https:" ? "wss" : "ws";
const socket = new WebSocket(`${protocol}://${window.location.host}/ws/session?userId=${userId}`);

Do not hardcode localhost in frontend code.

NPM:
Initialize frontend as an npm project.

Install ESLint dev dependencies:
- eslint ^6.8.0
- eslint-config-airbnb-base ^14.0.0
- eslint-plugin-import ^2.20.1

Add this script to package.json:
{
    "scripts": {
        "lint": "eslint **/*.js --ignore-pattern node_modules/"
    }
}

Create .eslintrc.json:
{
    "env": {
        "browser": true,
        "es6": true
    },
    "extends": [
        "airbnb-base"
    ],
    "globals": {
        "Atomics": "readonly",
        "SharedArrayBuffer": "readonly"
    },
    "parserOptions": {
        "ecmaVersion": 2018,
        "sourceType": "module"
    },
    "rules": {
        "indent": ["error", 4],
        "linebreak-style": "off"
    }
}

Code quality:
- Use ES modules.
- Keep API logic separate from UI rendering.
- Keep WebSocket logic in a separate module.
- Keep routing separate.
- Avoid large files.
- Avoid duplicated logic.
- No commented-out code.
- No console logs in final version.
- Handle API errors gracefully.
- Show user-friendly error notifications.
- Make sure npm run lint passes.

Acceptance criteria:
- Users can open the deployed website from different devices.
- Users can enter display names and join the same shared Eurovision 2026 session.
- Connected users appear in the lobby in real time.
- The first joined user becomes the host.
- Host can start voting.
- Users can vote for one Eurovision 2026 Grand Final contestant.
- Users can change their vote before voting closes.
- Votes update live through WebSocket.
- Host can close voting.
- Final results are shown after voting is closed.
- All 25 Eurovision 2026 Grand Final contestants are available for voting.
- At least 3 REST endpoints are used through fetch.
- WebSocket is used for live updates.
- SPA navigation works without full page reload.
- App works on desktop and mobile.
- App has Eurovision-inspired colors and party-like styling without copying official branding.
- App avoids unnecessary paid AWS services.
- App has no console errors.
- npm run lint passes.