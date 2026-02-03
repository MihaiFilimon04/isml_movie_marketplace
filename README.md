Movie Recommendation Marketplace

This project implements a Movie Recommendation Marketplace using agent-based modeling with the Mesa framework in Python. The simulation models interactions between users and movies and demonstrates how popularity emerges from repeated viewing decisions.
Project Description

The marketplace consists of two types of agents:
Movie Agents
Represent individual movies
Have a genre, rating, and popularity score
Popularity increases whenever a movie is watched
User Agents
Represent users of the platform
Have a preferred genre and a minimum rating threshold
Select movies based on preference, rating, and popularity
May explore non-optimal choices depending on model parameters
The model simulates how user behavior affects movie popularity over time.
Interactive Visualization
The project includes a web-based interface built with Mesa that allows real-time interaction with the simulation.
Features:
Sliders to adjust the number of users and movies
Parameters controlling exploration, popularity influence, and watch probability
Live charts showing popularity dynamics
A text panel displaying the most popular movies during the simulation

Running the Project
Install dependencies
pip install mesa

Run the simulation
python run_ui.py

Open the interface
http://127.0.0.1:8521

Project Structure
.
├── model_logic.py   # Agent definitions and simulation logic
├── run_ui.py        # Visualization and web server
└── README.md

Learning Goals

Understand agent-based modeling principles

Explore recommendation system behavior

Observe emergent market dynamics

Experiment with system parameters through an interactive U
