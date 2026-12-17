from slack_bolt_ai_agent.listeners import events


def register_listeners(app):
    events.register(app)
