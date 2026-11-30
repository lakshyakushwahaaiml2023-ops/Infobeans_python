'''49. Movie Streaming Platform
Features:

movies
subscriptions
watch history

Use abstract subscription plans.'''

from abc import ABC, abstractmethod


class Subscription(ABC):
  @abstractmethod
  def get_monthly_price(self):
    pass

  @abstractmethod
  def get_screen_limit(self):
    pass

  @abstractmethod
  def get_video_quality(self):
    pass

  def display_details(self):
    print(f"Plan: {self.plan_name} | Price: Rs. {self.get_monthly_price()}/month | Screens: {self.get_screen_limit()} | Quality: {self.get_video_quality()}")


class BasicPlan(Subscription):
  plan_name = "Basic"

  def get_monthly_price(self):
    return 199

  def get_screen_limit(self):
    return 1

  def get_video_quality(self):
    return "SD"


class StandardPlan(Subscription):
  plan_name = "Standard"

  def get_monthly_price(self):
    return 399

  def get_screen_limit(self):
    return 2

  def get_video_quality(self):
    return "HD"


class PremiumPlan(Subscription):
  plan_name = "Premium"

  def get_monthly_price(self):
    return 599

  def get_screen_limit(self):
    return 4

  def get_video_quality(self):
    return "4K"


class Movie:
  def __init__(self, title, genre, duration):
    self.__title = title
    self.__genre = genre
    self.__duration = duration

  def get_title(self):
    return self.__title

  def display_details(self):
    print(f"{self.__title} | Genre: {self.__genre} | Duration: {self.__duration} minutes")


class Subscriber:
  def __init__(self, name, subscription):
    self.__name = name
    self.__subscription = subscription
    self.__watch_history = []

  def update_subscription(self, subscription):
    self.__subscription = subscription

  def watch_movie(self, movie):
    self.__watch_history.append(movie.get_title())
    print(f"{self.__name} is watching '{movie.get_title()}'...")

  def display_watch_history(self):
    print(f"Watch history for {self.__name}:")
    if not self.__watch_history:
      print("No movies watched yet.")
      return

    for title in self.__watch_history:
      print(f"- {title}")


class StreamingPlatform:
  def __init__(self):
    self.__movies = {}
    self.__subscribers = {}

  def add_movie(self, movie):
    self.__movies[movie.get_title()] = movie
    print(f"'{movie.get_title()}' added to the movie catalog.")

  def display_movies(self):
    print("Available movies:")
    for movie in self.__movies.values():
      movie.display_details()

  def subscribe(self, name, subscription):
    if name in self.__subscribers:
      self.__subscribers[name].update_subscription(subscription)
    else:
      self.__subscribers[name] = Subscriber(name, subscription)

    print(f"{name} subscribed to the {subscription.plan_name} plan.")
    subscription.display_details()

  def watch_movie(self, name, title):
    subscriber = self.__subscribers.get(name)
    if subscriber is None:
      print(f"{name} does not have a subscription.")
      return

    movie = self.__movies.get(title)
    if movie is None:
      print(f"'{title}' is not available in the catalog.")
      return

    subscriber.watch_movie(movie)

  def display_watch_history(self, name):
    subscriber = self.__subscribers.get(name)
    if subscriber is None:
      print(f"{name} does not have a subscription.")
      return

    subscriber.display_watch_history()


platform = StreamingPlatform()
platform.add_movie(Movie("Inception", "Sci-Fi", 148))
platform.add_movie(Movie("The Lion King", "Animation", 88))
print()

platform.display_movies()
print()

platform.subscribe("Lakshya", PremiumPlan())
print()

platform.watch_movie("Lakshya", "Inception")
platform.watch_movie("Lakshya", "The Lion King")
print()

platform.display_watch_history("Lakshya")
