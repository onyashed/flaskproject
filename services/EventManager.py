import models.Event as Event
class EventManager:
    def add_event(event_description):
        new_event = Event(event=event_description)
        db.session.add(new_event)
        db.session.commit()
    
    