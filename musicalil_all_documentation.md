# musicalil

## Project Description
This app lets you effortlessly transfer playlists between Apple Music, Spotify, and YouTube. Simply import a playlist from one platform and generate a shareable link to a matching playlist on another. Once transferred, you can add songs from other platforms to the new playlist, creating a truly cross-platform listening experience. All past conversions are saved, so you can view and manage your previous transformations at any time.

## Product Requirements Document
Product Requirements Document (PRD)

1. Introduction

1.1 Project Name
musicalil

1.2 Project Overview
musicalil is a web application designed to simplify the transfer of music playlists between popular streaming platforms: Apple Music, Spotify, and YouTube. It addresses the common pain point of users being locked into specific ecosystems, enabling them to enjoy and share playlists across their preferred services. The application provides two primary modes of operation: a quick, non-login based transfer for public playlists and a more comprehensive logged-in experience that saves past conversions and allows for cross-platform playlist management.

1.3 Problem Statement
Users often subscribe to one primary music streaming platform (e.g., Apple Music) but encounter playlists they wish to enjoy or share that are exclusively available on other platforms (e.g., Spotify, YouTube). Manually recreating these playlists is time-consuming and cumbersome. Furthermore, there is a desire for a unified listening experience where playlists can seamlessly incorporate songs from various platforms and be shared universally without platform lock-in.

2. Goals

*   Enable effortless and accurate transfer of public playlists between Apple Music, Spotify, and YouTube.
*   Provide a convenient way for users to access and share playlists across different music streaming services.
*   Offer a persistent record of past conversions for logged-in users.
*   Ensure a highly intuitive, minimalistic, and playful user experience.
*   Establish a foundation for future monetization through advertising and donations without subscriptions.
*   Deliver a Minimum Viable Product (MVP) within a two-week timeframe.

3. Target Audience

*   **Music Enthusiasts:** Individuals who actively listen to music and frequently discover new playlists across various platforms.
*   **Cross-Platform Users:** People who subscribe to one music service but want to access content from others without manual recreation.
*   **Collaborative Listeners:** Users who wish to share playlists with friends, family, or colleagues regardless of their preferred music platform.

4. User Stories

*   As a user, I want to transfer a public playlist from Apple Music to Spotify so that I can listen to it on my preferred platform.
*   As a user, I want to paste a playlist URL without logging in so that I can quickly get a converted link for a different platform.
*   As a logged-in user, I want to connect my music service accounts (backend-managed) so that the app can create playlists on my behalf.
*   As a logged-in user, I want to view a list of all my past playlist conversions so that I can easily re-access them or review their details.
*   As a user, I want to see detailed statistics after a transfer, including the number of songs that succeeded and failed, and which specific songs failed, so that I understand the accuracy of the conversion.
*   As a user, I want the system to only match songs with 100% accuracy (title, artist, duration) so that the converted playlist is high-quality and free of incorrect tracks.
*   As a logged-in user, I want to be able to add songs from various platforms into a single "app-level" playlist so that I can create truly cross-platform collections.
*   As a logged-in user, I want to be able to take an "app-level" playlist and convert it to any supported platform so that I have flexibility in where I listen.

5. Features & Functionality

5.1 Core Playlist Conversion
*   **Input:** Users will paste a public playlist URL from Apple Music, Spotify, or YouTube into a designated input field.
*   **Source Platform Detection:** The system will automatically detect the source platform from the provided URL.
*   **Target Platform Selection:** Users will select the desired target platform (Apple Music, Spotify, or YouTube) from a dropdown or similar UI element.
*   **Song Matching Logic:**
    *   **Accuracy Priority:** The system will prioritize accuracy over inclusion. Only songs that meet strict matching criteria will be transferred.
    *   **Criteria:** A song is considered a match only if its "Title", "Artist", and "Duration" are identical across platforms. Any deviation will result in the song being marked as "failed to transfer".
*   **Output:** The system will generate a shareable link to the newly created matching playlist on the target platform.

5.2 User Flows
*   **5.2.1 Non-Logged-in User Flow (Quick Transfer)**
    1.  User lands on the application's homepage/quick transfer page.
    2.  User pastes a public playlist URL into the input field.
    3.  User selects the desired target platform.
    4.  User initiates the transfer.
    5.  System processes the transfer (using backend-managed accounts for playlist creation).
    6.  User is presented with: the new playlist link on the target platform, statistics (successful/failed songs), and a list of failed songs.
    7.  This conversion is not saved to any user account.
*   **5.2.2 Logged-in User Flow (Managed Conversions)**
    1.  User logs in (or registers) via Supabase Authentication.
    2.  User navigates to the "Transfer" section.
    3.  *Implicit:* Backend will have access to accounts for each service (Apple Music, Spotify, YouTube) to post playlists. Future iteration might involve personal account linking.
    4.  User selects the source platform (or it's auto-detected from URL).
    5.  User pastes a public playlist URL.
    6.  User selects the desired target platform.
    7.  User is prompted to choose: 
        *   **Create New Playlist:** Create a new playlist on the target platform and save it as a new "app-level" playlist in their musicalil account.
        *   **Add to Existing App-Level Playlist:** Transfer songs into an existing "app-level" playlist (an internal, platform-agnostic representation of a playlist).
    8.  User initiates the transfer.
    9.  System processes the transfer.
    10. User is presented with: the new playlist link on the target platform, detailed statistics (successful/failed songs, list of failed songs).
    11. The conversion details are saved to the user's "Past Conversions" history.

5.3 Past Conversions Management (Logged-in Users Only)
*   A dedicated section/dashboard will display a list of all past conversions for the logged-in user.
*   For each conversion, the following details will be visible:
    *   Original playlist URL.
    *   Transferred playlist URL on the target platform.
    *   Transfer Status: (e.g., "Completed with 280/300 songs transferred", "Failed to transfer 20 songs").
    *   Detailed breakdown of failed songs: Title, Artist, and potentially the reason for failure (e.g., "Not found", "Duration mismatch").
    *   Timestamp and Date of conversion.
    *   Total song count of the original playlist.
*   Users can click on past entries to revisit the converted playlist link.

5.4 Cross-Platform Playlist Abstraction ("App-Level Playlists")
*   The application will maintain an internal abstraction of a "playlist" that is decoupled from any specific music platform. This "app-level playlist" will hold metadata and song lists.
*   When a user performs a logged-in conversion, they can choose to save the result as a new "app-level playlist" or add the songs to an existing one.
*   "App-level playlists" can then be used as a source to generate new playlists on *any* supported target platform (e.g., create a Spotify playlist from an app-level playlist that was originally imported from Apple Music).

6. User Experience (UX) & Design

*   **Aesthetic:** The app will feature a minimalistic and "shiny" look, incorporating themes of music and playfulness. The overall feel will be clean, modern, and inviting.
*   **Color Palette:** The design will draw inspiration from Apple Music's aesthetic, utilizing similar color schemes and visual elements to evoke familiarity and sophistication.
*   **Intuition:** The user interface will be exceptionally intuitive, requiring minimal effort or prior knowledge to navigate. Steps for playlist transfer will be clearly guided.
*   **Ease of Use:** The primary focus is on simplicity and approachability, ensuring that "everyone can use" the application without feeling overwhelmed or confused.
*   **Feedback:** Users will receive immediate and clear visual feedback on the progress and outcome of their conversions, including success/failure states and detailed statistics.

7. Technical Requirements

7.1 API Integrations
*   The backend will integrate with the official APIs of Apple Music, Spotify, and YouTube.
*   Playlist creation on target platforms will occur from accounts that the backend has authorized access to. For logged-in users, this implies the backend will use its own configured accounts for the transfers initially. Future features may involve users linking their personal accounts.
*   Robust error handling for API rate limits, authentication failures, and malformed requests is critical.

7.2 Technology Stack
*   **Backend:** Python (preferred for stability and extensive libraries).
*   **Frontend:** Node.js (preferred for modern web development, potentially React/Vue/Angular framework).
*   **Database:** Supabase (PostgreSQL for relational data, real-time capabilities, and seamless integration with authentication).
*   **Authentication:** Supabase Auth (for user login and management).

7.3 Scalability
*   The architecture must support concurrent usage by a few thousands of users.
*   Individual playlists can contain up to 300 songs.
*   Each user should be able to manage up to 100 "app-level" playlists.
*   The system should be designed with modularity to allow for future horizontal scaling of components (e.g., dedicated workers for playlist processing).

7.4 Data Management
*   **User Data:** User IDs, authentication tokens (managed by Supabase Auth), and linked "app-level" playlist metadata.
*   **Playlist Data:** Stored in Supabase, including:
    *   Original platform URL, target platform URL.
    *   Timestamp of conversion.
    *   Success/failure counts for songs.
    *   List of failed songs (title, artist, reason).
    *   Reference to the associated user (if logged in).
    *   Structure for "app-level" playlists (song IDs, metadata, platform-agnostic). 

8. Monetization Strategy

*   **Advertising:** The primary source of revenue will be through non-intrusive advertising displayed within the application.
*   **Donations:** Users will have the option to make voluntary donations to support the project.
*   **No Subscription Model:** musicalil will remain a free-to-use service, ensuring accessibility to all users without a paywall.

9. Future Considerations & Roadmap

*   **Personal Account Linking:** Allowing logged-in users to link *their own* Apple Music, Spotify, and YouTube accounts for direct playlist management, rather than relying solely on backend-managed accounts. This would require significant architectural changes to handle user-specific OAuth flows and token management.
*   **Enhanced Transfer Flow:** Implementing features such as selecting specific songs for transfer, merging multiple source playlists into one, or supporting partial playlist transfers.
*   **Additional Platform Integrations:** Expanding support to other music streaming services like Pandora, Amazon Music, Tidal, etc.
*   **Real-time Conversion Updates:** Providing live progress updates during lengthy playlist conversions.
*   **Batch Conversions:** Ability to select and convert multiple playlists simultaneously.
*   **Playlist Editing:** Basic editing capabilities for "app-level" playlists within the musicalil app.
*   **Performance Optimization:** Ongoing efforts to reduce conversion times and improve overall application responsiveness as user base grows.

10. Key Performance Indicators (KPIs)

*   **Daily/Weekly Successful Transfers:** Number of unique playlist conversions completed.
*   **Song Match Accuracy Rate:** Percentage of songs successfully matched out of total attempted matches across all transfers.
*   **User Retention (Logged-in):** Percentage of registered users returning within a specified period.
*   **New User Acquisition:** Number of new unique users (both logged-in and non-logged-in) performing transfers.
*   **Revenue Generated:** Total income from advertising and donations.
*   **Average Conversion Time:** Time taken for a typical playlist conversion to complete.

11. Constraints & Assumptions

*   **Timeline:** MVP to be completed within two weeks.
*   **Budget:** Total development budget for MVP is $2500, supplemented by future revenues.
*   **API Accessibility:** Assumes continued access to necessary APIs from Apple Music, Spotify, and YouTube with sufficient rate limits for initial scalability targets.
*   **Public Playlists Only:** The MVP is strictly limited to public playlists. Support for private playlists is out of scope.
*   **Strict Matching:** The "100% accuracy" song matching logic is a strict requirement, meaning some songs may intentionally fail to transfer if a perfect match isn't found.
*   **Legal Compliance:** All API usage and data handling will strictly adhere to the terms of service of the respective music platforms and applicable data privacy regulations.
*   **Backend-Managed Accounts:** Initially, playlist creation on target platforms will occur from accounts that the backend controls or has access to, not directly from the user's personal accounts for the MVP.

## Technology Stack
TECHSTACK

This document outlines the recommended technology stack for the "musicalil" project, chosen to facilitate rapid development for an MVP within a two-week timeline and a $2500 budget, while ensuring scalability for future growth and adherence to specified technical preferences and user experience goals.

1.  FRONTEND TECHNOLOGIES

    *   **Framework:** React with Next.js
        *   **Justification:** React is a highly popular, component-based UI library known for its efficiency and large ecosystem, enabling rapid development of intuitive user interfaces. Next.js builds upon React, providing a robust framework with features like server-side rendering (SSR), static site generation (SSG), and API routes. This enhances performance, improves SEO, and streamlines the development workflow by offering integrated routing and build tooling. The "Node" preference for frontend is perfectly met by this choice, allowing for quick iteration to achieve the MVP within the two-week timeline.
    *   **Styling:** Tailwind CSS
        *   **Justification:** Tailwind CSS is a utility-first CSS framework that allows for rapid UI development by composing pre-defined classes directly in markup. This approach accelerates the implementation of the desired minimalistic, intuitive, and "shiny" aesthetic, offering precise control over design elements to achieve an Apple Music-like theme without being constrained by opinionated component libraries. Its flexibility ensures the design can be tailored exactly as desired within the tight timeline, supporting the desired UX design aesthetic.
    *   **UI Components (Optional/Augmented):** Headless UI (from Tailwind Labs)
        *   **Justification:** If more complex interactive components are needed (e.g., dropdowns, modals), Headless UI provides unstyled, accessible UI components that integrate seamlessly with Tailwind CSS, allowing for full control over styling while handling accessibility concerns, further speeding up development.

2.  BACKEND TECHNOLOGIES

    *   **Framework:** FastAPI
        *   **Justification:** FastAPI is a modern, high-performance Python web framework ideal for building robust APIs. Its asynchronous capabilities (`async/await`) are crucial for efficiently handling I/O-bound operations like making concurrent requests to external music APIs (Spotify, Apple Music, YouTube) without blocking the server. This is essential for achieving the specified scalability for a few thousands of users with playlists up to 300 songs each, ensuring responsiveness under load. FastAPI also provides automatic interactive API documentation (Swagger UI/ReDoc) out-of-the-box, significantly accelerating frontend-backend integration and development speed. This choice directly aligns with the "Python backend" preference and the rapid MVP goal.
    *   **Core Libraries:**
        *   **`httpx`:** For making asynchronous HTTP requests to external APIs, ensuring non-blocking operations critical for performance during API integrations.
        *   **`Pydantic`:** (Built into FastAPI) For data validation and settings management, ensuring robust and type-safe data handling for API inputs and outputs, which is vital for maintaining data integrity of past conversions and playlist details.
        *   **`asyncpg` / `SQLAlchemy` (with `asyncio` extension):** For asynchronous interaction with the PostgreSQL database within Supabase, ensuring efficient and performant database operations.
    *   **Music API Clients:**
        *   **`spotipy`:** A well-maintained and comprehensive Python client for the Spotify Web API.
        *   **`google-api-python-client`:** Official Python client library for interacting with Google APIs, including the YouTube Data API.
        *   **Custom Apple Music API Integration (using `httpx`):** Given the specific requirements and potential complexities of Apple Music's API (e.g., JWT for catalog, MusicKit for user library), a direct `httpx` approach will be used to interact with the API endpoints for fetching and creating playlists, leveraging server-to-server or master account access as per the project requirements ("system works with an account to each service that the backend has access to, and the playlist will be posted from those accounts").
        *   **Justification:** These libraries are essential for reliable and efficient communication with the respective music platforms, enabling the core functionality of importing playlist links, searching for matching songs, and exporting new playlists. This setup supports the precise "playlist matching logic accuracy" requirements (title, artist, duration) by allowing granular control over song data retrieval and comparison.

3.  DATABASE & AUTHENTICATION

    *   **Solution:** Supabase (PostgreSQL Database & GoTrue Authentication)
        *   **Justification:** As explicitly requested, Supabase provides a powerful, managed PostgreSQL database that will serve as the central data store for all application data. This includes user information, abstract playlist representations (decoupled from specific platforms), detailed transfer history (original playlist URL, transferred status, song success/failure, timestamp, song counts), and song matching results. Supabase also natively integrates GoTrue for robust user authentication (handling user registration, login, and session management), which is crucial for both the logged-in and non-logged-in user flows. Its real-time capabilities could also be leveraged for future features. This integrated solution significantly reduces backend development effort and operational overhead, aligning perfectly with the tight timeline and budget expectations.

4.  EXTERNAL INTEGRATIONS

    *   **Music Platforms:** Apple Music API, Spotify Web API, YouTube Data API
        *   **Justification:** These are the foundational APIs enabling the core cross-platform playlist transfer functionality. The backend will interact with these APIs using dedicated system accounts to create and manage playlists, providing shareable links to users. This approach simplifies the initial MVP by centralizing playlist creation from the app's accounts, aligning with the "backend has access to, and the playlist will be posted from those accounts" requirement.
    *   **Advertisement/Donation Platforms:** (To be defined based on specific provider research)
        *   **Justification:** For future monetization via advertising and donations (as per "monetization_future_features"), integrations with platforms like Google AdSense, Buy Me a Coffee, or Stripe for custom donation forms will be explored. This is a future consideration that won't impact the core MVP architecture directly but is noted for future planning.

5.  INFRASTRUCTURE & DEPLOYMENT

    *   **Frontend Hosting:** Vercel
        *   **Justification:** Vercel offers seamless and optimized deployment for Next.js applications, including serverless functions for API routes if any frontend-specific logic needs to be hosted there. It provides a generous free tier suitable for the MVP and scales efficiently for future growth.
    *   **Backend Hosting:** Render / Fly.io
        *   **Justification:** Render and Fly.io are modern, cost-effective platforms that provide easy deployment and management of Python web services. They offer a simple way to deploy FastAPI applications with automatic scaling capabilities, ensuring the backend can handle the anticipated load of a few thousands of users with playlists up to 300 songs each without significant infrastructure management overhead. This choice fits within the budget and timeline constraints.
    *   **Database & Auth Hosting:** Supabase Managed Service
        *   **Justification:** As a managed service, Supabase handles all database and authentication infrastructure, backups, and scaling, eliminating the need for manual setup and maintenance and allowing the team to focus purely on application development.

6.  DEVELOPMENT TOOLS & PRACTICES

    *   **Version Control:** Git & GitHub
        *   **Justification:** Standard for collaborative development, enabling version tracking, code reviews, and streamlined teamwork for efficient development within the MVP timeframe.
    *   **Package Managers:** npm/Yarn (Frontend), pip (Backend)
        *   **Justification:** Essential for managing project dependencies reliably.
    *   **Code Formatting:** Prettier (Frontend), Black (Backend)
        *   **Justification:** Ensures consistent code style across the project, improving readability and reducing cognitive load, which is crucial for quick development and potential future collaboration.
    *   **Linting:** ESLint (Frontend), Ruff / Pylint (Backend)
        *   **Justification:** Identifies and flags programmatic errors, stylistic errors, and suspicious constructs, contributing to higher code quality and fewer bugs, which is essential for a robust MVP.
    *   **Testing Frameworks:** Jest & React Testing Library (Frontend), Pytest (Backend)
        *   **Justification:** Critical for ensuring the reliability and correctness of the application, especially for complex song matching logic and API integrations. Implementing tests from the MVP phase will support future feature development and refactoring, guaranteeing the "accuracy over putting songs that don't match" principle.
    *   **Project Management:** Trello / Notion (or similar lightweight tool)
        *   **Justification:** To track tasks, progress, and maintain a clear roadmap for the two-week MVP sprint, ensuring efficient resource allocation and adherence to the timeline.

7.  OVERALL STACK JUSTIFICATION

    The chosen technology stack for "musicalil" is a deliberate selection to meet the project's specific requirements comprehensively:
    *   **Rapid MVP Development:** React with Next.js (frontend), FastAPI (backend), and Supabase (database/auth) are all renowned for their developer productivity, modern features, and extensive ecosystems, enabling quick iteration and deployment within the two-week timeline.
    *   **Scalability:** FastAPI's asynchronous nature, Supabase's managed PostgreSQL, and modern deployment platforms like Vercel/Render provide a solid foundation to scale to "a few thousands of users, with playlists up to 300 songs each, every user can have up to 100 playlists" without major architectural overhauls.
    *   **Cost-Effectiveness:** Utilizing popular open-source frameworks, coupled with generous free tiers and competitive pricing from managed services (Supabase, Vercel, Render), keeps the project well within the "$2500 total + plus any revenues" budget.
    *   **Technical Preferences:** The stack fully adheres to the specified preferences for a Python backend, Node-based frontend, and Supabase for database and authentication.
    *   **User Experience:** React/Next.js combined with Tailwind CSS allows for meticulous control over the UI, facilitating the creation of a minimalistic, intuitive, and visually appealing "shiny" interface with an Apple Music-like theme, as desired.
    *   **Accuracy & Robustness:** The focus on well-tested API client libraries for music platforms and the ability to implement precise matching logic within the Python backend ensures the "accuracy over putting songs that don't match" requirement is met, prioritizing quality. The robust data management schema in Supabase will accurately capture all "past conversions data management" details.

## Project Structure
PROJECTSTRUCTURE

This document details the file and folder organization for the "musicalil" project, providing a clear map of the codebase structure. It's designed to facilitate navigation, understanding, and maintenance for developers.

**1. Project Root (`musicalil/`)**

*   `.env.example`: An example file for environment variables required by the application (e.g., API keys, Supabase URLs). Developers should copy this to `.env` and fill in their specific credentials.
*   `README.md`: The main project README, providing a high-level overview, setup instructions, and quick start guides for the entire application.
*   `docker-compose.yml`: Defines a multi-container Docker application for local development, orchestrating the backend, frontend, and potentially a local Supabase instance or mock services for testing.

**2. Backend (`backend/`)**

This directory houses the Python-based server-side application. It's responsible for core business logic, interacting with external music APIs, managing data in Supabase, and serving the API endpoints for the frontend.

*   `src/`: Contains the main source code for the backend application.
    *   `api/`: Defines the REST API endpoints exposed by the backend.
        *   `v1/`: API version 1. All initial API endpoints reside here to allow for future versioning and backward compatibility.
            *   `auth.py`: Handles user authentication related endpoints (e.g., login, signup) by interfacing with Supabase Auth.
            *   `conversions.py`: Endpoints for retrieving, managing, and viewing past playlist conversions for logged-in users. This supports the requirement to "view and manage your previous transformations".
            *   `playlists.py`: Endpoints for managing "musicalil" abstract playlists, which are decoupled from platform-specific playlists. This allows users to create cross-platform playlists.
            *   `transfers.py`: Core endpoints for initiating and monitoring playlist transfers, including both logged-in and non-logged-in transfer flows.
    *   `core/`: Contains fundamental, project-specific core logic that is central to the application's unique value proposition.
        *   `exceptions.py`: Custom exception classes used throughout the backend for consistent error handling.
        *   `factory.py`: A factory module responsible for instantiating the correct platform-specific client (e.g., Spotify, Apple Music) based on the input platform, ensuring a unified interface.
        *   `song_matcher.py`: Implements the core song matching logic, prioritizing accuracy based on title, artist, and duration. This is crucial for ensuring "it has to be the same title match, artist + title and duration. if it is not 100 percent that I don't want it".
    *   `database/`: Handles all interactions with the Supabase database.
        *   `repositories/`: Implements the Repository pattern for abstracting database operations, making the business logic decoupled from the ORM or direct database calls.
            *   `conversion_repository.py`: Manages persistence and retrieval of playlist conversion data.
            *   `playlist_repository.py`: Manages persistence and retrieval of "musicalil" abstract playlist data.
            *   `song_repository.py`: Manages persistence and retrieval of song data associated with playlists/conversions.
        *   `supabase_client.py`: The direct interface for interacting with the Supabase Python client library, handling initialization and basic CRUD operations.
    *   `integrations/`: Modules responsible for interfacing with external music service APIs. This is where the backend accesses its own accounts for each service.
        *   `apple_music_client.py`: Client for interacting with the Apple Music API.
        *   `platform_adapter.py`: Defines an abstract base class or interface that all platform-specific clients must implement, ensuring consistency and enabling polymorphism in the `factory.py`.
        *   `spotify_client.py`: Client for interacting with the Spotify API.
        *   `youtube_client.py`: Client for interacting with the YouTube Data API.
    *   `models/`: Defines the data models (e.g., using Pydantic for validation and serialization) used across the application.
        *   `conversion_model.py`: Data structure for past conversion records, including status, song counts, and timestamps.
        *   `playlist_model.py`: Data structure for "musicalil" abstract playlists.
        *   `song_model.py`: Data structure for individual songs.
    *   `services/`: Contains the business logic and orchestration layers.
        *   `auth_service.py`: Encapsulates logic related to user authentication and authorization using Supabase Auth.
        *   `conversion_service.py`: Manages the lifecycle and retrieval of conversion records, including statistics like successful/failed songs.
        *   `playlist_service.py`: Manages the creation, retrieval, and modification of "musicalil" abstract playlists.
        *   `transfer_orchestrator.py`: The central service that orchestrates the entire playlist transfer process, coordinating calls to `song_matcher.py`, platform clients, and `conversion_service.py`.
    *   `utils/`: Contains general utility functions and helpers.
        *   `logger.py`: Centralized logging configuration.
        *   `validation.py`: Utility functions for data validation.
    *   `main.py`: The entry point for the backend application (e.g., a FastAPI application instance).
*   `tests/`: Contains automated tests for the backend.
    *   `integration/`: Tests that verify the interaction between multiple backend components or with external services (mocked).
    *   `unit/`: Isolated tests for individual functions and classes.
*   `venv/`: The Python virtual environment, containing all project dependencies.
*   `Dockerfile`: Defines the Docker image for the backend application, enabling containerization for consistent deployment.
*   `requirements.txt`: Lists all Python dependencies required by the backend.

**3. Frontend (`frontend/`)**

This directory contains the Node.js-based client-side application (likely React/Vue/Angular for the "intuitive" and "shiny look" UX). It handles the user interface, user interactions, and communication with the backend API.

*   `public/`: Static assets served directly by the web server.
    *   `index.html`: The main HTML file for the single-page application.
    *   `manifest.json`: Web app manifest for progressive web app (PWA) features.
*   `src/`: Contains the main source code for the frontend application.
    *   `assets/`: Stores static assets like images, icons, and theme-related files.
        *   `icons/`: SVG or image icons used in the UI.
        *   `images/`: Static images (e.g., logos, background images).
        *   `themes/`: Contains styling configurations for different visual themes, enabling the "shiny look, with themes of music and playfulness" and "similar to apples music theme".
            *   `apple-music-theme.js`: Specific theme definitions for an Apple Music-like aesthetic.
            *   `dark-light-mode.js`: Logic and definitions for switching between dark and light modes.
    *   `components/`: Reusable UI components that can be composed to build pages.
        *   `common/`: Generic components (e.g., buttons, input fields, modals).
        *   `playlist/`: Components related to displaying and managing playlists.
        *   `transfer/`: Components specifically for the playlist transfer interface.
    *   `contexts/`: (If using React Context API) Provides global state management.
        *   `AuthContext.js`: Manages user authentication state across the application.
        *   `ThemeContext.js`: Manages the currently active UI theme.
    *   `hooks/`: (If using React) Custom React Hooks for reusable logic.
        *   `useApi.js`: A custom hook for simplifying API calls to the backend.
    *   `pages/`: Top-level components that represent different routes or views of the application.
        *   `AuthPage.jsx`: The login and signup interface, interacting with Supabase Auth on the client side.
        *   `ConversionHistoryPage.jsx`: Displays the list of past conversions for logged-in users.
        *   `HomePage.jsx`: The landing page for anonymous users, allowing direct public playlist transfers.
        *   `TransferPage.jsx`: The main interface for performing playlist transfers, integrating user input and displaying transfer progress/results.
    *   `services/`: Handles client-side interactions with external APIs.
        *   `api.js`: Client for communicating with the `musicalil` backend API.
        *   `supabase.js`: Initializes and exposes the Supabase client for client-side authentication and potentially direct database access (if frontend needs to read public data directly).
    *   `styles/`: Global styling configurations and CSS files.
        *   `global.css`: Global CSS rules and resets.
        *   `variables.css`: CSS custom properties for colors, fonts, spacing, etc.
    *   `utils/`: General utility functions for the frontend.
        *   `helpers.js`: Various helper functions (e.g., date formatting, URL parsing).
    *   `App.jsx`: The root component of the frontend application.
    *   `index.js`: The main entry point for the frontend application, where the root component is rendered.
*   `tests/`: Contains automated tests for the frontend.
    *   `e2e/`: End-to-end tests (e.g., using Playwright or Cypress) simulating user interactions across the application.
    *   `unit/`: Isolated tests for individual frontend components and functions.
*   `package.json`: Defines project metadata and lists all Node.js dependencies for the frontend.
*   `yarn.lock` or `package-lock.json`: Locks dependency versions for consistent builds.

**4. Database (`database/`)**

This directory manages the Supabase (PostgreSQL) database schema and migrations.

*   `migrations/`: Contains SQL scripts for database schema changes, ensuring version control and easy updates.
    *   `001_create_users_table.sql`: Initial script for the `users` table (managed by Supabase Auth).
    *   `002_create_playlists_table.sql`: Script to create the `playlists` table, representing "musicalil" abstract playlists decoupled from specific platforms.
    *   `003_create_conversions_table.sql`: Script to create the `conversions` table, storing details of past transfers including success/failure rates and song details.
*   `schema.sql`: A comprehensive SQL dump of the current database schema, often generated from the latest migrations for quick reference.

**5. Documentation (`docs/`)**

This directory stores all project documentation, separate from the code.

*   `architecture/`: Documents key architectural decisions and patterns.
    *   `decision_log.md`: A log of significant architectural choices and their rationale.
*   `api-reference.md`: Detailed documentation of the backend REST API endpoints.
*   `deployment.md`: Instructions and guides for deploying the application to production environments.
*   `PROJECTSTRUCTURE.md`: This very document, detailing the file and folder organization.
*   `README.md`: A more detailed README for the documentation section itself.

**6. Scripts (`scripts/`)**

Contains various utility scripts for development, build, and deployment tasks.

*   `build.sh`: A script to build both frontend and backend for deployment.
*   `deploy.sh`: A simplified script for deploying the application (e.g., to a cloud provider).
*   `dev_setup.sh`: A script for initial developer setup, including installing dependencies and configuring environment.
*   `start_dev.sh`: A convenience script to start all necessary services for local development (e.g., frontend server, backend server).

**7. CI/CD (`.github/` - Optional, for GitHub Actions)**

*   `workflows/`: Contains workflow definitions for Continuous Integration and Continuous Deployment.
    *   `ci-cd.yml`: Defines the CI/CD pipeline, including steps for running tests, building artifacts, and deploying.

## Database Schema Design
SCHEMADESIGN



1. OVERVIEW

The \"musicalil\" database schema is designed to manage user data, music platforms, canonical song information, and most importantly, the core functionality of playlist transfer and management. It emphasizes a "decoupled playlist" abstraction, allowing users to create, store, and transform playlists within the application that are independent of any single external music platform. All past conversion attempts and their detailed outcomes are meticulously recorded.



The database is built on PostgreSQL, leveraging Supabase for hosting and authentication, ensuring scalability for thousands of users and robust data management for playlists with up to 300 songs each, and up to 100 playlists per user.



2. KEY RELATIONSHIPS

- USERS can own APP_PLAYLISTS and initiate TRANSFERS.

- APP_PLAYLISTS are central abstractions, containing SONGS (via APP_PLAYLIST_SONGS).

- TRANSFERS record conversion events, linking a source EXTERNAL_PLAYLIST to an APP_PLAYLIST and a destination EXTERNAL_PLAYLIST on a specific PLATFORM.

- SONGS are canonical representations of music tracks, used for accurate matching during TRANSFERS.

- TRANSFER_SONG_DETAILS provide granular status updates for each song within a TRANSFER.



3. TABLE DEFINITIONS



3.1. users

Purpose: Stores user profiles linked to Supabase authentication.

Columns:

  - id: UUID (Primary Key, Foreign Key to auth.users.id)

  - created_at: TIMESTAMPTZ (Default: NOW())

  - username: TEXT (Unique, Nullable)

  - email: TEXT (Unique, Nullable, typically handled by auth.users)

  - last_login: TIMESTAMPTZ (Nullable)

Indexes:

  - INDEX (username)

  - INDEX (email)

Relationships:

  - References auth.users.id (Supabase authentication).

  - Referenced by app_playlists.user_id.

  - Referenced by transfers.user_id.



3.2. platforms

Purpose: Defines the supported external music streaming platforms.

Columns:

  - id: INT (Primary Key, Generated Always As Identity)

  - name: TEXT (Unique, Not Null) - e.g., 'Spotify', 'Apple Music', 'YouTube Music'

  - display_name: TEXT (Not Null) - e.g., 'Spotify', 'Apple Music', 'YouTube'

Indexes:

  - INDEX (name)

Relationships:

  - Referenced by external_playlists.platform_id.

  - Referenced by transfers.destination_platform_id.



3.3. songs

Purpose: Stores canonical information for individual music tracks, used for accurate matching across platforms.

Columns:

  - id: UUID (Primary Key, Default: gen_random_uuid())

  - title: TEXT (Not Null)

  - artist: TEXT (Not Null) - Primary artist

  - duration_ms: INT (Not Null) - Duration in milliseconds

  - isrc: TEXT (Unique, Nullable) - Industry Standard Recording Code

  - spotify_id: TEXT (Unique, Nullable) - Platform-specific ID for Spotify

  - apple_music_id: TEXT (Unique, Nullable) - Platform-specific ID for Apple Music

  - youtube_id: TEXT (Unique, Nullable) - Platform-specific ID for YouTube Music

  - created_at: TIMESTAMPTZ (Default: NOW())

Indexes:

  - UNIQUE INDEX (title, artist, duration_ms) - Ensures canonical song entries and aids matching logic.

  - INDEX (isrc)

Relationships:

  - Referenced by app_playlist_songs.song_id.

  - Referenced by transfer_song_details.matched_song_id.



3.4. external_playlists

Purpose: Represents a playlist existing on an external music platform. Can be the source or destination of a transfer.

Columns:

  - id: UUID (Primary Key, Default: gen_random_uuid())

  - platform_id: INT (Not Null, Foreign Key to platforms.id)

  - external_url: TEXT (Unique, Not Null) - The public URL of the playlist on its platform

  - external_id: TEXT (Unique, Nullable) - The platform's internal API ID for the playlist

  - title: TEXT (Not Null) - Title as fetched from the external platform

  - description: TEXT (Nullable) - Description as fetched from the external platform

  - owner_name: TEXT (Nullable) - Name of the playlist creator on the external platform

  - total_songs_at_fetch: INT (Not Null) - Number of songs when the playlist was first parsed/fetched

  - created_at: TIMESTAMPTZ (Default: NOW())

  - last_fetched_at: TIMESTAMPTZ (Nullable) - Timestamp of the last content fetch from the external platform

Indexes:

  - INDEX (platform_id)

  - INDEX (external_url)

Relationships:

  - References platforms.id.

  - Referenced by transfers.source_external_playlist_id.

  - Referenced by transfers.destination_external_playlist_id.



3.5. app_playlists

Purpose: The central, abstracted playlist within the application. These are the playlists users create, manage, and can convert between platforms. Decoupled from specific external platforms.

Columns:

  - id: UUID (Primary Key, Default: gen_random_uuid())

  - user_id: UUID (Nullable, Foreign Key to users.id) - NULL for anonymous/session-based playlists (not directly "managed" by a user unless claimed).

  - title: TEXT (Not Null) - User-defined or derived title for the app-level playlist.

  - description: TEXT (Nullable)

  - created_at: TIMESTAMPTZ (Default: NOW())

  - is_public: BOOLEAN (Default: FALSE) - Indicates if this app-level playlist can be publicly shared or accessed.

Indexes:

  - INDEX (user_id)

Relationships:

  - References users.id.

  - Referenced by app_playlist_songs.app_playlist_id.

  - Referenced by transfers.associated_app_playlist_id.



3.6. app_playlist_songs

Purpose: Junction table defining the songs contained within an app_playlist and their order.

Columns:

  - app_playlist_id: UUID (Primary Key, Foreign Key to app_playlists.id)

  - song_id: UUID (Primary Key, Foreign Key to songs.id)

  - song_order: INT (Not Null) - The sequential order of the song within the playlist.

  - added_at: TIMESTAMPTZ (Default: NOW())

Indexes:

  - INDEX (app_playlist_id)

  - INDEX (song_id)

Relationships:

  - References app_playlists.id.

  - References songs.id.



3.7. transfers

Purpose: Records each instance of a playlist conversion event, including its source, destination, and overall status.

Columns:

  - id: UUID (Primary Key, Default: gen_random_uuid())

  - user_id: UUID (Nullable, Foreign Key to users.id) - NULL if the transfer was initiated by an anonymous user.

  - source_external_playlist_id: UUID (Not Null, Foreign Key to external_playlists.id) - The original playlist link used as input.

  - destination_platform_id: INT (Not Null, Foreign Key to platforms.id) - The target platform for the conversion.

  - destination_external_playlist_id: UUID (Nullable, Foreign Key to external_playlists.id) - The new playlist created on the target platform (NULL if creation failed).

  - associated_app_playlist_id: UUID (Not Null, Foreign Key to app_playlists.id) - The app-level playlist involved in this transfer, acting as the intermediary data store.

  - status: TEXT (Not Null, Default: 'PENDING') - Current state of the transfer (e.g., 'PENDING', 'SUCCESS', 'PARTIAL_SUCCESS', 'FAILED').

  - total_songs_attempted: INT (Not Null) - Total number of songs tried for transfer from the source.

  - songs_succeeded: INT (Not Null, Default: 0) - Count of songs successfully matched and added to the destination.

  - songs_failed: INT (Not Null, Default: 0) - Count of songs that could not be matched or added.

  - created_at: TIMESTAMPTZ (Default: NOW()) - Timestamp of transfer initiation.

  - completed_at: TIMESTAMPTZ (Nullable) - Timestamp when the transfer process concluded.

Indexes:

  - INDEX (user_id)

  - INDEX (source_external_playlist_id)

  - INDEX (destination_platform_id)

  - INDEX (associated_app_playlist_id)

  - INDEX (created_at DESC) - For chronological history retrieval.

Relationships:

  - References users.id.

  - References external_playlists.id (for source).

  - References platforms.id (for destination platform).

  - References external_playlists.id (for destination).

  - References app_playlists.id.

  - Referenced by transfer_song_details.transfer_id.



3.8. transfer_song_details

Purpose: Provides granular details for each song's outcome within a specific transfer, including success/failure and reasons.

Columns:

  - id: UUID (Primary Key, Default: gen_random_uuid())

  - transfer_id: UUID (Not Null, Foreign Key to transfers.id)

  - source_song_title: TEXT (Not Null) - Raw title of the song from the source playlist.

  - source_song_artist: TEXT (Not Null) - Raw artist of the song from the source playlist.

  - source_song_duration_ms: INT (Not Null) - Raw duration of the song from the source playlist.

  - matched_song_id: UUID (Nullable, Foreign Key to songs.id) - The UUID of the canonical song found in the 'songs' table (NULL if no match).

  - status: TEXT (Not Null) - Specific status for this song (e.g., 'MATCHED', 'NO_MATCH', 'ERROR_FETCHING_SOURCE_SONG', 'ERROR_ADDING_TO_DESTINATION').

  - error_message: TEXT (Nullable) - Detailed error message or reason for 'NO_MATCH' or 'ERROR' statuses.

  - transferred_to_destination_platform: BOOLEAN (Not Null, Default: FALSE) - Indicates if this song was successfully added to the *external* destination playlist.

  - added_to_app_playlist: BOOLEAN (Not Null, Default: FALSE) - Indicates if this song was successfully added to the *app-level* playlist.

  - created_at: TIMESTAMPTZ (Default: NOW())

Indexes:

  - INDEX (transfer_id) - For quick retrieval of all song details for a given transfer.

  - INDEX (matched_song_id)

Relationships:

  - References transfers.id.

  - References songs.id.

## User Flow
USERFLOW DOCUMENT: musicalil

**1. Introduction**
This document outlines the detailed user journeys within the musicalil application, covering various scenarios from guest usage to advanced features for logged-in users. It describes the sequential steps users take, the screens they interact with, the specific elements on each screen, and core interaction patterns. The design intent is to deliver a minimalistic, intuitive, and "shiny" user experience, inspired by Apple Music's aesthetic, ensuring effortless and enjoyable use for everyone.

**2. User Roles**
*   **Guest User:** An unauthenticated user who can perform quick, one-off playlist transfers. Conversions are not saved to a user profile.
*   **Registered User:** An authenticated user who can perform transfers, save past conversions, manage custom "musicalil playlists," and add songs from various platforms to these internal playlists. Authentication is handled via Supabase (preferring social logins).

**3. Core User Flows**

**3.1. Flow 1: Guest User - Quick Playlist Transfer**

**Goal:** Transfer a public playlist from one music platform to another without requiring login or account creation.

**Actors:** Guest User

**Pre-conditions:** User possesses a public playlist URL from Apple Music, Spotify, or YouTube.

**Steps:**

1.  **Screen: Homepage / Guest Transfer Interface**
    *   **Description:** The initial landing page of the application. It prominently features the core functionality: playlist transfer. The layout is clean, inviting, and minimalistic, with a visual theme aligning with Apple Music's aesthetic (e.g., subtle gradients, rounded corners, clean typography).
    *   **Elements:**
        *   **Input Field:** "Paste your playlist link here..." (placeholder text). This is the primary interactive element.
        *   **Dropdown/Selector (Source Platform):** "From:" (Options: "Auto-detect", "Apple Music", "Spotify", "YouTube"). Auto-detection is attempted upon URL paste.
        *   **Dropdown/Selector (Target Platform):** "To:" (Options: "Apple Music", "Spotify", "YouTube").
        *   **Button:** "Transfer Now" – a large, visually prominent call-to-action button.
        *   **Optional/Subtle:** "Log In / Sign Up" prompt or link, less prominent than the transfer functionality.
    *   **Interaction:** The user pastes a playlist URL into the input field. The system attempts to auto-detect the source platform. The user then selects the desired target platform from the dropdown. Finally, they click the "Transfer Now" button to initiate the transfer.

2.  **Screen: Transfer Progress & Results**
    *   **Description:** This screen provides real-time feedback during the transfer process and then presents the outcome. It maintains the minimalistic and clean aesthetic.
    *   **Elements:**
        *   **Progress Indicator:** A spinner or progress bar displayed while the transfer is ongoing (e.g., "Transferring playlist...").
        *   **Transfer Summary:** Once complete, displays:
            *   "Transfer Complete!" or "Transfer Failed!" message.
            *   "Songs Transferred:" [X] / [Y] (X = successfully transferred, Y = total in original playlist).
            *   "Songs Failed:" [Z] (Z = songs that could not be matched).
        *   **Failed Songs List (Expandable):** A section (e.g., an accordion or collapsible list) detailing which songs failed, including their "Title", "Artist", and "Reason for failure" (e.g., "Not found on Spotify", "No exact match").
        *   **Button:** "Open Playlist on [Target Platform Name]" – a prominent button linking directly to the newly created playlist on the target service.
        *   **Call to Action:** "Want to save this transfer and more? Sign Up or Log In!" (with links to respective pages).
    *   **Interaction:** The user observes the transfer progress. Upon completion, they review the statistics and the list of any failed songs. They can click the "Open Playlist" button to immediately access the transferred playlist on the external platform. This transfer is not saved for future reference for guest users.

**3.2. Flow 2: Registered User - Account Creation & Login**

**Goal:** Allow users to create a new account or log in to an existing one to access persistent features.

**Actors:** New User, Returning User

**Pre-conditions:** None (for new user); Account exists (for returning user).

**Steps:**

1.  **Screen: Homepage / Login & Signup Access**
    *   **Description:** The homepage, which provides a clear pathway to authentication.
    *   **Elements:**
        *   **Button/Link:** "Log In / Sign Up" (typically located in the header or as a prominent feature on the page).
    *   **Interaction:** User clicks the "Log In / Sign Up" button to proceed to the authentication interface.

2.  **Screen: Login / Sign Up Interface (Modal or Dedicated Page)**
    *   **Description:** A secure and intuitive interface for user authentication, prioritizing ease of use through social logins. Integrates with Supabase for backend authentication.
    *   **Elements:**
        *   **Social Login Buttons:** "Continue with Google", "Continue with Apple", "Continue with Spotify" (or other relevant platforms). These are visually prominent.
        *   **Email Input:** "Email address" field.
        *   **Password Input:** "Password" field.
        *   **Button:** "Log In" or "Sign Up" (contextual, changes based on form state).
        *   **Link:** "Forgot Password?"
        *   **Toggle/Link:** "Don't have an account? Sign Up" / "Already have an account? Log In" – allows switching between login and registration forms.
    *   **Interaction:** User chooses their preferred login method (social or email/password). If creating a new account, they complete the registration process. Upon successful authentication, the user is redirected to their personalized dashboard, typically the logged-in transfer screen.

**3.3. Flow 3: Registered User - Transfer Playlist (with Saving & musicalil Playlist Creation)**

**Goal:** Transfer a public playlist from one platform to another, with the added benefits of saving the transfer details and optionally creating an internal "musicalil playlist."

**Actors:** Registered User

**Pre-conditions:** User is logged in. User has a public playlist URL.

**Steps:**

1.  **Screen: Dashboard / Logged-in Transfer Interface**
    *   **Description:** Similar to the guest transfer screen but embedded within the user's logged-in dashboard. This interface includes persistent navigation options for "Past Conversions," "My Playlists," and "Settings."
    *   **Elements:**
        *   **Input Field:** "Playlist URL" (e.g., `https://open.spotify.com/playlist/...`).
        *   **Dropdown/Selector (Source Platform):** "From:" (Options: "Auto-detect", "Apple Music", "Spotify", "YouTube").
        *   **Dropdown/Selector (Target Platform):** "To:" (Options: "Apple Music", "Spotify", "YouTube").
        *   **Checkbox/Toggle:** "Create a new musicalil playlist from this transfer" (Default: Checked). This action creates an internal, platform-agnostic playlist representation within the app.
        *   **Dropdown/Selector (Conditional):** "Add to existing musicalil playlist" (Appears if "Create a new musicalil playlist" is unchecked). Allows selecting from a list of the user's pre-existing musicalil playlists.
        *   **Button:** "Transfer Playlist" – the main action button.
        *   **Navigation:** Links to "Past Conversions", "My Playlists", "Settings" (typically in a sidebar or header).
    *   **Interaction:** The user pastes a playlist URL, selects source and target platforms. They decide whether to create a new musicalil playlist from this transfer or append the songs to an existing one. Finally, they click "Transfer Playlist."

2.  **Screen: Transfer Progress & Results (Logged-in Version)**
    *   **Description:** Identical to the guest flow's confirmation screen in terms of displaying transfer statistics (songs succeeded/failed, list of failed songs) and the "Open Playlist" button.
    *   **Additional Elements for Logged-in User:**
        *   **Link:** "View in Past Conversions" – navigates directly to the detailed record of this transfer.
        *   **Link:** "Go to My Playlists" – appears if a new musicalil playlist was created, linking to its detail page.
    *   **Interaction:** The user reviews the transfer outcome. They can open the newly created playlist on the target platform, or navigate to their dashboard to manage their saved transfers or newly created musicalil playlists. The transfer details are automatically saved in their "Past Conversions" history.

**3.4. Flow 4: Registered User - View & Manage Past Conversions**

**Goal:** Allow the user to review detailed records of all their past playlist transfers.

**Actors:** Registered User

**Pre-conditions:** User is logged in, and has performed at least one transfer that was saved.

**Steps:**

1.  **Screen: Dashboard / Navigation**
    *   **Description:** The user's personalized dashboard.
    *   **Elements:**
        *   **Navigation Link:** "Past Conversions" (typically located in a sidebar or main navigation menu).
    *   **Interaction:** User clicks "Past Conversions."

2.  **Screen: Past Conversions List**
    *   **Description:** A chronological list of all previously performed playlist transfers. The interface supports easy scanning and navigation.
    *   **Elements (for each conversion entry):**
        *   **Summary Card/Row:**
            *   Original Playlist Name (or URL if name couldn't be retrieved).
            *   Source Platform Icon & Name.
            *   Target Platform Icon & Name.
            *   Date & Timestamp of Transfer.
            *   Transfer Status (e.g., "X/Y Songs Transferred," "Partial Success," "Failed").
            *   **Button/Link:** "View Details" – to access comprehensive information about that specific transfer.
    *   **Interaction:** User can scroll through the list, or click "View Details" on any specific transfer entry to see more information.

3.  **Screen: Past Conversion Details**
    *   **Description:** A comprehensive view of a selected past transfer, providing all relevant data.
    *   **Elements:**
        *   **Original Playlist Information:** Name, Original URL, Source Platform.
        *   **Transferred Playlist Information:** Name (on target platform), Target URL, Target Platform.
        *   **Transfer Metadata:** Timestamp of transfer, Total songs in original playlist, Songs successfully transferred count, Songs failed count.
        *   **Detailed Failed Songs List:** A clear list of each song that failed to transfer, including "Title", "Artist", and the "Reason for failure" (e.g., "Not found on target platform", "Mismatch in duration").
        *   **Button:** "Open Transferred Playlist" (on the target platform).
        *   **Button:** "Re-transfer This Playlist" (Allows re-initiating the transfer, potentially to a different target platform, or if source playlist has updated).
        *   **Button:** "Delete Transfer Record" (Requires confirmation modal).
        *   **Link:** "Associated musicalil Playlist" (if a musicalil playlist was created during this transfer).
    *   **Interaction:** User reviews the detailed information, can open the resulting playlist, re-attempt the transfer, or delete the record from their history.

**3.5. Flow 5: Registered User - Manage "musicalil Playlists"**

**Goal:** Allow users to view, create, edit, and transfer their internal, platform-agnostic playlists.

**Actors:** Registered User

**Pre-conditions:** User is logged in.

**Steps:**

1.  **Screen: Dashboard / Navigation**
    *   **Description:** The user's personalized dashboard.
    *   **Elements:**
        *   **Navigation Link:** "My Playlists" (typically located in a sidebar or main navigation menu).
    *   **Interaction:** User clicks "My Playlists."

2.  **Screen: My musicalil Playlists List**
    *   **Description:** A list of all musicalil playlists created by the user. This serves as the central hub for managing their cross-platform music collections.
    *   **Elements (for each musicalil playlist entry):**
        *   **Playlist Card/Row:**
            *   Playlist Name.
            *   Number of Songs.
            *   Date Created / Last Modified.
            *   **Button/Link:** "View / Edit" – to go to the detailed editor for the playlist.
            *   **Button:** "Transfer to Platform" – a shortcut to initiate a transfer of this musicalil playlist to an external platform.
            *   **Button:** "Delete" (Requires confirmation modal).
        *   **Button:** "+ Create New Playlist" – to start building a musicalil playlist from scratch.
    *   **Interaction:** User can browse their playlists, click to edit one, initiate a transfer of an existing playlist, or create a brand new musicalil playlist.

3.  **Screen: musicalil Playlist Details / Editor**
    *   **Description:** A dedicated screen for viewing and modifying a specific musicalil playlist. This is where the cross-platform song aggregation and management occurs.
    *   **Elements:**
        *   **Playlist Header:** Editable "Playlist Name" and optional "Description" fields.
        *   **Song List:** A display of all songs currently in the musicalil playlist. Each song entry includes:
            *   "Title", "Artist", "Album" (if available).
            *   Original Source Platform Icon (if known/relevant from initial import).
            *   **Button:** "Remove Song" (from this musicalil playlist).
        *   **"Add Songs" Section:**
            *   **Search Input:** "Search for songs..." – allows searching across linked platforms.
            *   **Dropdown/Selector:** "Search on:" (Options: "All Platforms", "Apple Music", "Spotify", "YouTube").
            *   **Search Results Area:** Displays songs matching the search query, with a prominent "Add to Playlist" button next to each result.
            *   **Input Field:** "Paste Song Link" – allows adding specific songs via URL.
        *   **Button:** "Save Changes" – to persist any modifications to the playlist.
        *   **Button:** "Transfer this Playlist to a Platform" – initiates a new transfer flow for this specific musicalil playlist.
    *   **Interaction:** User can rename the playlist, add or remove songs, and save their changes. The search functionality queries the backend's access to the various music services. Clicking "Transfer this Playlist" leads to the next step.

4.  **Screen: Transfer musicalil Playlist to Platform**
    *   **Description:** A simplified transfer interface specifically for transferring a musicalil playlist to an external platform.
    *   **Elements:**
        *   **Display:** "Transferring: [Name of musicalil playlist]" (read-only).
        *   **Dropdown/Selector:** "Target Platform" (Options: "Apple Music", "Spotify", "YouTube").
        *   **Input Field (Optional):** "New Playlist Name on [Target Platform]" (defaults to the musicalil playlist's name, user can override).
        *   **Button:** "Start Transfer" – to begin the process.
    *   **Interaction:** User selects the desired target platform and can optionally rename the playlist for the external service. Clicking "Start Transfer" initiates the process, leading to the "Transfer Progress & Results" screen (similar to Flow 3, step 2).

**4. Interaction Patterns**

*   **Platform Selection:** Consistent use of dropdowns or distinct icon-based selectors for source and target platforms, ensuring clarity.
*   **Progress Indicators:** Clear visual feedback (spinners, progress bars, status messages) during all asynchronous operations (transfers, song searches, saves) to manage user expectations.
*   **Error Handling:** User-friendly and actionable error messages for failed operations (e.g., "Invalid URL provided," "Song could not be found," "Transfer failed due to API limits").
*   **Modals/Dialogs:** Employed for critical confirmations (e.g., "Are you sure you want to delete this playlist?") or for transient information displays.
*   **Search & Filter:** Implement intuitive search bars and filtering options within list views (e.g., "Past Conversions," "My Playlists") to help users quickly find specific items.
*   **Responsiveness:** The UI will be designed to adapt fluidly across different screen sizes, providing an optimal experience on desktop, tablet, and mobile devices.
*   **"Shiny" Aesthetic:** Subtle animations on button hovers and clicks, smooth screen transitions, and visually appealing interactive elements to enhance the user experience. This includes the use of soft gradients, rounded corners, and a vibrant yet harmonious color palette reminiscent of Apple Music.
*   **Tooltips/Onboarding Hints:** Brief, contextual tooltips or a brief onboarding flow for first-time users to explain unique concepts like "musicalil playlists."

**5. Wireframe Descriptions (Conceptual Guidance)**

*   **General Layout:** Clean, spacious design. Ample white space. Prioritize clear visual hierarchy.
*   **Navigation:** For logged-in users, a persistent left-hand sidebar or top navigation bar will house links to "Past Conversions," "My Playlists," and "Settings."
*   **Input Fields:** Prominent, clearly labeled, and visually distinct. Rounded corners for a softer, modern feel.
*   **Buttons:** Large, easily tappable/clickable. Primary action buttons (e.g., "Transfer Now") will be more visually emphasized with vibrant colors and subtle gradients.
*   **List Views:** Utilize card-based or row-based layouts for "Past Conversions" and "My Playlists," allowing for quick scanning of summary information and a clear click target for details.
*   **Detail Views:** Well-organized sections for information, with clear labels and logical grouping of related elements (e.g., all song-related info together, all transfer metadata together).
*   **Iconography:** Use intuitive, universally recognized icons for actions (e.g., delete, add, play) and platforms (Spotify, Apple Music, YouTube logos).

**6. Edge Cases & Considerations**

*   **Invalid Playlist URL:** Client-side validation to provide immediate feedback, followed by robust server-side validation. User receives an error message: "Invalid playlist URL. Please ensure it's a public link from Apple Music, Spotify, or YouTube."
*   **Source Platform Auto-Detection Failure:** If auto-detection cannot determine the source platform, the "From:" dropdown will default to "Auto-detect" or prompt the user to select manually.
*   **Zero Songs Transferred:** If no songs from the source playlist can be matched on the target platform, the results screen will clearly state "0/Y Songs Transferred" and list all failed songs.
*   **API Rate Limits:** Implement resilient backend handling for API rate limits imposed by music services. If a limit is reached, inform the user (e.g., "Too many requests. Please try again in X minutes" or notify them that the transfer is queued).
*   **Song Matching Accuracy:** Strict adherence to the specified logic (Title + Artist + Duration for 100% confidence). If a song does not meet this threshold, it will be accurately reported as "failed" and excluded from the transfer, prioritizing accuracy over simply including potentially incorrect matches.
*   **Playlist Naming Conflicts on Target Platform:** When creating a new playlist on an external service, if a playlist with the exact same name already exists, the system should either append a unique identifier (e.g., "(1)") or prompt the user to provide a different name.
*   **Authentication Token Expiry:** Graceful handling of expired Supabase authentication tokens, prompting the user to re-authenticate as needed. For potential future features involving direct user-account linking to music services, similar re-authentication flows would be required.
*   **Scalability for Users & Playlists:** The design assumes the backend (Python) and frontend (Node) with Supabase can handle the stated load (thousands of users, 300-song playlists, 100 playlists per user), and the UI will reflect efficient data loading and pagination for large lists.

## Styling Guidelines
**STYLING**

**1. Introduction**
The "Musicalil" styling guidelines are crafted to define a consistent, intuitive, and visually appealing user experience. Our aim is to create an app that feels minimalistic, highly intuitive, and "shiny," while infusing themes of music and playfulness. The design draws significant inspiration from Apple Music's clean, modern, and vibrant aesthetic, ensuring a user-friendly and delightful journey for managing cross-platform music playlists.

**2. Design Principles (UI/UX Principles)**
2.1.  **Minimalism & Clarity:**
    *   **Purpose:** To prevent cognitive overload and maintain user focus on the core functionality of playlist transfer and management.
    *   **Application:** Layouts will be clean and uncluttered, utilizing ample whitespace. Only essential information will be displayed prominently, with unnecessary embellishments avoided to ensure a straightforward user experience.

2.2.  **Intuitive & Effortless:**
    *   **Purpose:** To ensure the app is "very easy to use" for "everyone," regardless of their technical proficiency.
    *   **Application:** Navigation paths will be clear and logical, interaction patterns predictable. Standard UI components will be employed, and instructional text will be concise. Core user flows will require minimal steps to complete actions.

2.3.  **Shiny & Polished:**
    *   **Purpose:** To achieve a modern, high-quality, and premium aesthetic that feels "shiny."
    *   **Application:** This will be achieved through the strategic use of subtle gradients on backgrounds or prominent elements, soft and diffused shadows for depth, polished button states, and smooth, performance-optimized animations that enhance rather than distract from the content.

2.4.  **Musical & Playful:**
    *   **Purpose:** To reflect the app's domain (music) and create an enjoyable, engaging user experience.
    *   **Application:** Strategic use of music-related iconography, vibrant accent colors, and subtle, engaging micro-interactions (e.g., loading animations, success state feedback) will infuse personality into the app.

2.5.  **Cross-Platform Harmony:**
    *   **Purpose:** To visually bridge different music platforms and maintain a consistent brand identity for "Musicalil."
    *   **Application:** While inspired by Apple Music, the design will possess a unique identity representing "Musicalil"s value proposition. The interface will offer a harmonious experience, irrespective of the playlist's origin or destination platform.

2.6.  **User Feedback & Transparency:**
    *   **Purpose:** To keep users informed about the status of their actions, particularly during playlist transfers.
    *   **Application:** Immediate visual feedback will be provided for all interactions (e.g., button presses, loading states). Clear progress indicators will track transfers, and explicit success/failure messages will be displayed with actionable details.

**3. Color Palette**
Inspired by Apple Music's vibrant yet clean aesthetic, the "Musicalil" color palette combines versatile neutral tones with dynamic, expressive accents.

3.1.  **Primary Palette:**
    *   **Background (Canvas):** `#FFFFFF` (Pure White) - Used for main content areas, providing a clean, bright, and expansive foundation.
    *   **Off-White/Light Gray (Subtle Contrast):** `#F8F8F8` - For subtle background variations, card backgrounds, or delicate dividers, adding depth without visual clutter.
    *   **Dark Text (Primary):** `#1A1A1A` (Near Black) - For primary headlines, body text, ensuring maximum readability and strong visual presence.
    *   **Medium Gray Text (Secondary):** `#666666` - For secondary information, captions, and helper text, providing clear readability without overwhelming the primary content.
    *   **Light Gray (Borders/Dividers):** `#E0E0E0` - For subtle UI element borders, separators, and disabled states, maintaining a clean and minimalistic look.

3.2.  **Accent Palette:**
    *   **Primary Accent (Musicalil Red):** `#FF455F` (Vibrant Red/Pink)
        *   **Usage:** Predominantly for primary Call-to-Action buttons (e.g., "Transfer Playlist"), active states, highlights, key UI elements that demand immediate user attention, and progress indicators. This color evokes energy, passion, and urgency.
    *   **Secondary Accent (Musicalil Blue-Violet):** `#5B4CFD` (Deep Blue/Purple)
        *   **Usage:** For secondary actions, interactive links, categorization tags, active tabs or navigation items, and decorative elements. This color provides a complementary contrast and adds depth to the interface.
    *   **Success Green:** `#4CAF50` - Dedicated for indicating successful operations, completions, and positive feedback messages.
    *   **Error Red:** `#D32F2F` - Used specifically for error messages and warnings, ensuring clear communication of issues. This is distinct from the primary accent where context allows.

**4. Typography**
The chosen typography for "Musicalil" prioritizes readability, a modern aesthetic, and a friendly yet professional tone, aligning perfectly with the app's goals of being "easy to use" and "minimalistic."

4.1.  **Font Family:**
    *   **Primary:** `'Inter'`, sans-serif
        *   **Fallback:** system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Open Sans", "Helvetica Neue", sans-serif
        *   **Rationale:** Inter is an extensively optimized and highly legible sans-serif typeface, specifically designed for user interfaces. It offers a clean, modern aesthetic similar to Apple's San Francisco font, contributing to the desired "shiny" and intuitive feel. System fallbacks ensure optimal rendering and a native look across various platforms.

4.2.  **Font Weights:**
    *   **Light (300):** For subtle details or large, decorative text.
    *   **Regular (400):** Standard font weight for body text, labels, and general content.
    *   **Medium (500):** For emphasis, certain button text, and slightly more prominent labels.
    *   **Semi-Bold (600):** For subheadings, important labels, and elements requiring moderate emphasis.
    *   **Bold (700):** Reserved for main headings, strong emphasis, and primary call-to-action text, ensuring high visibility.

4.3.  **Typographic Scale (Scalable using `rem` or `em` units):**
    *   **H1 (Page Title):** `2.5rem` (40px) - Bold (700)
    *   **H2 (Section Title):** `2rem` (32px) - Semi-Bold (600)
    *   **H3 (Card Title/Subtitle):** `1.5rem` (24px) - Semi-Bold (600)
    *   **Body Text (Paragraphs):** `1rem` (16px) - Regular (400)
    *   **Small Text (Captions/Meta):** `0.875rem` (14px) - Regular (400)
    *   **Button Text:** `1rem` (16px) - Medium (500)
    *   **Link Text:** `1rem` (16px) - Regular (400) or Medium (500) with Primary Accent color.

4.4.  **Line Height & Letter Spacing:**
    *   **Line Height:** Approximately `1.5` for body text to ensure comfortable reading. Headings will use a tighter line height (e.g., `1.2`) for compact appearance.
    *   **Letter Spacing:** Generally set to `0` (normal). Very subtle negative kerning may be applied to large headings if necessary for optical balance.

**5. Iconography**
Icons in "Musicalil" will be simple, clear, and consistent in style, complementing the minimalistic and intuitive design language.

5.1.  **Style:**
    *   **Line-based (Outline):** The predominant style will be outline icons with a consistent stroke weight, providing a light and modern feel.
    *   **Filled:** Used sparingly for active states of icons, or for highly prominent and universally recognized symbols (e.g., play/pause buttons) that require stronger visual emphasis.
    *   **Rounded Corners:** Icons will feature slight rounding on corners to maintain a friendly and approachable aesthetic.

5.2.  **Color:**
    *   **Default:** The `Dark Text` color (`#1A1A1A`) or `Medium Gray Text` (`#666666`).
    *   **Active/Interactive:** The `Primary Accent` (`#FF455F`) or `Secondary Accent` (`#5B4CFD`) will be used for interactive elements and active states.
    *   **Platform-specific icons:** For external platform indicators (e.g., Apple Music, Spotify, YouTube), their official brand colors will be used to ensure instant recognition.

5.3.  **Usage:**
    *   Icons will serve as visual aids for navigation, actions (e.g., "Add," "Delete," "Share"), and status indicators (e.g., success checkmark, error 'X').
    *   Subtle animations on hover or active states will be incorporated to enhance playfulness and provide clear feedback.

**6. Imagery**
Visual content, especially album art, is a crucial element of the music experience in "Musicalil."

6.1.  **Album Art:**
    *   **Prominence:** Album art will be displayed prominently and appropriately sized where relevant (e.g., within playlist details, past conversions list items, individual song entries).
    *   **Quality:** Prioritize the use of high-resolution images to maintain the "shiny" and polished aesthetic.
    *   **Fallbacks:** Implement tasteful placeholder images or a default music icon when album art is unavailable, ensuring a consistent and pleasant visual experience without broken images.
    *   **Clipping/Scaling:** Images will be carefully cropped or scaled using `object-fit: cover` to fit their containers without distortion, maintaining aspect ratio.

6.2.  **Illustrations/Graphics:**
    *   If illustrations or larger graphics are incorporated for empty states or onboarding, they will complement the "playful" and "music" themes, aligning with the overall minimalistic and clean aesthetic.
    *   Avoid overly complex or distracting graphics that might detract from the core content or user flow.

**7. UI Elements & Interaction**

7.1.  **Buttons:**
    *   **Primary Call-to-Action:** Solid fill with the `Primary Accent` color (`#FF455F`), white text. Feature subtle rounded corners. A soft, diffused shadow will be applied on hover to enhance the "shiny" effect and indicate interactivity.
    *   **Secondary Action:** Outline in `Secondary Accent` color (`#5B4CFD`) or `Primary Accent`, with a transparent background and text colored to match the outline.
    *   **Tertiary/Text Buttons:** Text-only buttons, typically using `Medium Gray Text` (`#666666`) or `Secondary Accent` for links, for less prominent actions.
    *   **Hover/Active States:** Clear visual feedback (e.g., subtle color shift, slight scale, soft glow) will indicate interactivity.
    *   **Disabled State:** Features a light gray background/text and reduced opacity, with no interactive feedback, to clearly communicate non-interactability.

7.2.  **Input Fields:**
    *   Clean white background with a light gray border (`#E0E0E0`).
    *   Clear labels will be positioned top-aligned or as elegant floating labels.
    *   **Focus State:** The border color will change to `Primary Accent` (`#FF455F`) or `Secondary Accent` (`#5B4CFD`) to indicate active input.
    *   **Error State:** The border color will change to `Error Red` (`#D32F2F`) and will be accompanied by a concise error message.

7.3.  **Cards:**
    *   Cards will be utilized for displaying distinct content blocks such as playlist entries, past conversions, or individual song listings.
    *   They will feature a clean white background (`#FFFFFF`) or `Off-White` (`#F8F8F8`).
    *   Subtle rounded corners will be consistently applied.
    *   A soft, diffused shadow will be used to create a "shiny" effect, lifting elements visually off the background and adding depth.
    *   Consistent padding and spacing will be maintained for all content within cards.

7.4.  **Navigation:**
    *   Navigation elements will use clear, concise labels.
    *   The active state for navigation items will be visually distinct (e.g., `Primary Accent` indicator, bold text).
    *   Placement will be intuitive (e.g., top bar for global actions, side navigation for main sections).

7.5.  **Progress Indicators:**
    *   Linear progress bars or circular loaders will be used to show ongoing processes.
    *   The primary color for progress indicators will be the `Primary Accent` (`#FF455F`).
    *   Clear percentages or descriptive status messages (e.g., "Processing...", "Matching Songs...", "Creating Playlist...") will accompany indicators during transfers.

7.6.  **Modals/Dialogs:**
    *   Modals will feature a minimalistic design with a clear, concise title and content.
    *   An overlay with a subtle dark backdrop will ensure focus on the modal content.
    *   Prominent action buttons will be clearly displayed within the modal.

**8. Accessibility**
Ensuring "Musicalil" is usable by all individuals is a core principle.

8.1.  **Color Contrast:**
    *   All text and interactive elements must meet WCAG 2.1 AA standards for color contrast ratio (minimum 4.5:1 for small text, 3:1 for large text/graphics).
    *   Tooling to check contrast will be integrated into the design and development workflow.

8.2.  **Font Sizing:**
    *   Relative units (`rem`, `em`) will be used for font sizes to allow for user-scalable text, accommodating different user preferences and accessibility needs.
    *   Default text sizes will be sufficiently large for comfortable reading on various devices.

8.3.  **Interactive Elements:**
    *   All interactive elements (buttons, links, form fields) will have clearly defined hover, focus, and active states.
    *   Sufficient tap target sizes will be ensured for mobile interfaces (minimum 44x44 CSS pixels).
    *   Proper ARIA attributes and semantic HTML will be utilized for optimal screen reader compatibility.

8.4.  **Visual Hierarchy:**
    *   Consistent use of headings, strong visual cues (e.g., bolding, color), and spacing will structure content logically, aiding navigation and comprehension for all users, including those relying on assistive technologies.

**9. Theming & Playfulness**
While adhering to a consistent core aesthetic, "Musicalil" will subtly incorporate elements of playfulness to enhance the user experience.

9.1.  **Micro-animations:**
    *   Subtle, quick, and purposeful animations will be used on button clicks, icon interactions, or element transitions. These micro-animations will add delight and provide immediate feedback without causing distraction or slowing down the user experience.
    *   Examples include a slight bounce on successful actions or a gentle fade for element changes.

9.2.  **Celebration Feedback:**
    *   Upon successful playlist transfer, a small, delightful visual effect or animation will reinforce the "playful" aspect. This could be a "sparkle" effect, a subtle burst of musical notes, or a celebratory icon animation.

9.3.  **Contextual Visuals:**
    *   Consideration will be given to using subtle background patterns or small, tastefully designed decorative elements that evoke musical themes (e.g., abstract sound waves, musical notes). These elements will be used sparingly in specific sections to add character without overwhelming the primary content or minimalistic design.
