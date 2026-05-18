# ── Broker 

class EventBroker:
    def __init__(self):
        self._subscribers: dict[str, list[object]] = defaultdict(list)

    def subscribe(self, event: str, handler: object):
        self._subscribers[event].append(handler)
        print(f"broker: '{handler.__name__}' subscribed to '{event}'")

    def publish(self, event: str, data: dict):
        print(f"\nbroker: received '{event}' event, routing to {len(self._subscribers[event])} subscriber(s)")
        for handler in self._subscribers[event]:
            handler(event, data)

# ── Subscribers 

def logger(event: str, data: dict):
    print(f"  logger:  LOG  | {event} | {data}")

def notifier(event: str, data: dict):
    score = data.get("score", "??")
    teams = f"{data['home']} vs {data['away']}"
    print(f"  notifier: PUSH NOTIFICATION: '{teams}' now {score}")

def scoreboard_widget(event: str, data: dict):
    score = data.get("score", "??")
    print(f"  display: | {data['home']} {score} {data['away']} ** live ** |")

# ── Setup 

broker = EventBroker()

broker.subscribe("baseball",   logger)
broker.subscribe("baseball",   notifier)   # notifier only cares about baseball
broker.subscribe("basketball", logger)
broker.subscribe("basketball", scoreboard_widget)  # display only cares about basketball

# ── Publishers 

# A baseball feed publishes a score update
broker.publish("baseball", {
    "home": "Astros", "away": "Mariners", "score": "11–1", "Inning": 8
})

# A basketball feed publishes a score update
broker.publish("basketball", {
    "home": "Lakers", "away": "Celtics", "score": "88–91", "quarter": 4
})
