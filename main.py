import time
from datetime import datetime, timedelta

class SequenceBuilder:
    def __init__(self, leads, templates):
        self.leads = leads  # List of dicts: {'email': '...', 'step': 0, 'last_sent': None}
        self.templates = templates  # List of strings

    def process_queue(self):
        for lead in self.leads:
            if lead['step'] >= len(self.templates):
                continue
            
            # Wait 3 days between steps
            if lead['last_sent'] and (datetime.now() - lead['last_sent']).days < 3:
                continue
            
            self.send_email(lead)

    def send_email(self, lead):
        template = self.templates[lead['step']]
        print(f"Sending Step {lead['step']} to {lead['email']}: {template[:30]}...")
        lead['step'] += 1
        lead['last_sent'] = datetime.now()
        time.sleep(1) # Basic throttling

# Usage
leads_data = [{'email': 'tech@example.com', 'step': 0, 'last_sent': None}]
templates_data = ["Hi {name}, check this tool!", "Following up on my last email.", "Last try!"]
builder = SequenceBuilder(leads_data, templates_data)
builder.process_queue()