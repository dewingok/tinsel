import yaml
import random
import smtplib


class Person:
    def __init__(self, name, email, dont_pair):
        self.name = name
        self.email = email
        self.dont_pair = dont_pair

    def __str__(self):
        return f"{self.name} <{self.email}>"


class Pair:
    def __init__(self, giver, receiver):
        self.giver = giver
        self.receiver = receiver

    def __str__(self):
        return f"{self.giver.name} ---> {self.receiver.name}"


def parse_config(config_path):
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def verify_config(config):
    required = ("PARTICIPANTS", "MESSAGE")
    for key in required:
        if key not in config:
            raise Exception(f"Required parameter {key} not in config file!")

    if len(config["PARTICIPANTS"]) < 2:
        raise Exception("Not enough participants found in config.")


def choose_receiver(giver, receivers):
    available_receivers = [
        r for r in receivers if r.name not in giver.dont_pair and r.name != giver.name
    ]
    if not available_receivers:
        raise Exception(f"No valid receiver for {giver.name}. Try again.")
    choice = random.choice(available_receivers)

    return choice


def create_pairs(givers, receivers, max_attempts=1000):
    for attempt in range(max_attempts):
        pairs = []
        unmatched_givers = list(givers)
        unmatched_receivers = list(receivers)

        random.shuffle(unmatched_givers)
        random.shuffle(unmatched_receivers)

        try:
            for giver in unmatched_givers:
                receiver = choose_receiver(giver, unmatched_receivers)
                unmatched_receivers.remove(receiver)
                pairs.append(Pair(giver, receiver))
            return pairs
        except Exception:
            # If an exception occurs, continue to the next attempt
            continue
    raise Exception(
        "Could not create valid pairs after many attempts. Check your 'dont_pair' rules."
    )


def assign_categories_to_participants(participants, categories):
    assignments = {}
    available_categories = list(categories)
    random.shuffle(available_categories)

    if len(participants) > len(categories):
        # If more participants than categories, cycle through categories
        for i, participant in enumerate(participants):
            assignments[participant] = available_categories[
                i % len(available_categories)
            ]
    else:
        # If more categories than participants, assign unique categories until participants run out
        for i, participant in enumerate(participants):
            assignments[participant] = available_categories[i]
    return assignments


def send_email(sender_email, sender_password, recipient_email, subject, body):
    from email.mime.text import MIMEText

    msg = MIMEText(body, _charset="utf-8")
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)
