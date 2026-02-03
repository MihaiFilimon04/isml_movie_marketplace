from mesa.visualization.modules import ChartModule, TextElement
from mesa.visualization.ModularVisualization import ModularServer
from mesa.visualization.UserParam import Slider

from model_logic import MarketplaceModel, MovieAgent


# --- Text Panel: Trending Movies ---
class TopMovieElement(TextElement):
    def render(self, model):
        movies = [a for a in model.schedule.agents if isinstance(a, MovieAgent)]
        top_movies = sorted(movies, key=lambda m: m.popularity, reverse=True)[:5]

        html = "<h3>🔥 Trending Now</h3>"
        if not top_movies or top_movies[0].popularity == 0:
            html += "No watches yet. Click <b>Start</b>."
            return html

        for m in top_movies:
            html += f"<b>{m.name}</b> ({m.genre}, {m.rating}⭐): {m.popularity} views<br>"
        return html


# --- Chart: Avg popularity + total views ---
chart = ChartModule(
    [
        {"Label": "Avg Popularity", "Color": "Black"},
        {"Label": "Total Views", "Color": "Blue"},
    ],
    data_collector_name="datacollector",
)

top_list = TopMovieElement()

# --- Sliders ---
model_params = {
    "num_users": Slider("Number of Users", 20, 5, 50, 1),
    "num_movies": Slider("Number of Movies", 10, 5, 50, 1),
    "watch_prob": Slider("Watch probability", 0.8, 0.0, 1.0, 0.05),
    "explore_rate": Slider("Explore rate (ε)", 0.2, 0.0, 1.0, 0.05),
    "popularity_weight": Slider("Popularity weight", 0.1, 0.0, 1.0, 0.05),
    "seed": Slider("Seed", 42, 0, 999, 1),
}

server = ModularServer(
    MarketplaceModel,
    [top_list, chart],
    "Movie Marketplace Simulation",
    model_params,
)

server.port = 8521

if __name__ == "__main__":
    server.launch()
