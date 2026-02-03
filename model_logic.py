import random
import mesa

GENRES = ["Action", "Comedy", "Drama", "Sci-Fi"]


# --- Model reporters (for charts) ---
def get_avg_popularity(model):
    movies = [a for a in model.schedule.agents if isinstance(a, MovieAgent)]
    return sum(m.popularity for m in movies) / len(movies) if movies else 0


def get_total_views(model):
    movies = [a for a in model.schedule.agents if isinstance(a, MovieAgent)]
    return sum(m.popularity for m in movies) if movies else 0


# --- 1) Movie Agent ---
class MovieAgent(mesa.Agent):
    def __init__(self, unique_id, model, genre, rating):
        super().__init__(unique_id, model)
        self.genre = genre
        self.rating = rating
        self.popularity = 0
        self.name = f"Movie #{unique_id}"

    def step(self):
        # Passive: exists to be watched
        pass


# --- 2) User Agent ---
class UserAgent(mesa.Agent):
    def __init__(self, unique_id, model, preferred_genre, min_rating_threshold):
        super().__init__(unique_id, model)
        self.preferred_genre = preferred_genre
        self.min_rating_threshold = min_rating_threshold
        self.watched_movie_ids = set()  # prevent rewatching (keeps "marketplace" feel)

    def step(self):
        # (C) Users sometimes don't watch at all
        if self.model.random.random() > self.model.watch_prob:
            return

        # Find candidate movies
        movies = [a for a in self.model.schedule.agents if isinstance(a, MovieAgent)]
        candidates = [
            m for m in movies
            if m.genre == self.preferred_genre
            and m.rating >= self.min_rating_threshold
            and m.unique_id not in self.watched_movie_ids
        ]
        if not candidates:
            return

        # Scoring function: rating + popularity influence
        def score(m):
            return m.rating + self.model.popularity_weight * m.popularity

        # (B) ε-greedy exploration:
        # with probability explore_rate pick random candidate, else pick best by score
        if self.model.random.random() < self.model.explore_rate:
            chosen = self.model.random.choice(candidates)
        else:
            chosen = max(candidates, key=score)

        # Watch movie
        self.watched_movie_ids.add(chosen.unique_id)
        chosen.popularity += 1


# --- 3) Marketplace Model ---
class MarketplaceModel(mesa.Model):
    def __init__(
        self,
        num_users=10,
        num_movies=20,
        watch_prob=0.8,
        explore_rate=0.2,
        popularity_weight=0.1,
        seed=42,
    ):
        super().__init__()
        self.random = random.Random(seed)

        # Parameters exposed to UI
        self.watch_prob = float(watch_prob)
        self.explore_rate = float(explore_rate)
        self.popularity_weight = float(popularity_weight)

        self.schedule = mesa.time.RandomActivation(self)

        # Add Movies
        for i in range(int(num_movies)):
            m = MovieAgent(
                i,
                self,
                genre=self.random.choice(GENRES),
                rating=round(self.random.uniform(5.0, 9.9), 1),
            )
            self.schedule.add(m)

        # Add Users (IDs start after movies)
        for j in range(int(num_users)):
            u = UserAgent(
                int(num_movies) + j,
                self,
                preferred_genre=self.random.choice(GENRES),
                min_rating_threshold=round(self.random.uniform(6.0, 9.0), 1),
            )
            self.schedule.add(u)

        # Data collector for charts
        self.datacollector = mesa.DataCollector(
            model_reporters={
                "Avg Popularity": get_avg_popularity,
                "Total Views": get_total_views,
            }
        )

    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()
