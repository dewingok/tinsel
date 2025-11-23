import click


import os
from tinsel import santa


@click.group()
def cli():
    pass


@cli.command()
@click.option(
    "--config",
    default="santa_config.yaml",
    help="Path to the Secret Santa configuration YAML file.",
)
@click.option("--send", is_flag=True, help="Send Secret Santa emails.")
def secret_santa(config, send):
    """Assigns Secret Santas and optionally sends out emails."""
    try:
        config_data = santa.parse_config(config)
        santa.verify_config(config_data)

        participants_data = config_data["PARTICIPANTS"]
        givers = []
        for p in participants_data:
            givers.append(santa.Person(p["name"], p["email"], p.get("dont_pair", [])))

        receivers = list(givers)  # Create a copy for receivers
        pairs = santa.create_pairs(givers, receivers)

        if not send:
            click.echo("\nTest pairings:\n")
            for pair in pairs:
                click.echo(str(pair))
            click.echo(
                "\nTo send out emails with new pairings, call with the --send argument.\n"
            )
        else:
            sender_email = os.environ.get("SANTA_EMAIL")
            sender_password = os.environ.get("SANTA_PASSWORD")

            if not sender_email or not sender_password:
                raise Exception(
                    "SANTA_EMAIL and SANTA_PASSWORD environment variables must be set to send emails."
                )

            subject = "Your Secret Santa Assignment!"
            for pair in pairs:
                body = config_data["MESSAGE"].format(
                    pair.giver.name, pair.receiver.name
                )
                santa.send_email(
                    sender_email, sender_password, pair.giver.email, subject, body
                )
                click.echo(f"Email sent to {pair.giver.name} <{pair.giver.email}>")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        exit(1)


@cli.command()
@click.option(
    "--config",
    default="santa_config.yaml",
    help="Path to the Secret Santa configuration YAML file.",
)
@click.option("--send", is_flag=True, help="Send category assignment emails.")
def assign_categories(config, send):
    """Assigns participants to stocking stuffer categories and optionally sends out emails."""
    try:
        config_data = santa.parse_config(config)
        santa.verify_config(config_data)

        participants_data = config_data["PARTICIPANTS"]
        categories = config_data.get("CATEGORIES", [])

        if not categories:
            raise Exception("No categories found in config file.")

        givers = []
        for p in participants_data:
            givers.append(santa.Person(p["name"], p["email"], p.get("dont_pair", [])))

        assignments = santa.assign_categories_to_participants(givers, categories)

        if not send:
            click.echo("\nCategory Assignments:\n")
            for participant, category in assignments.items():
                click.echo(f"{participant.name} -> {category}")
            click.echo(
                "\nTo send out emails with new category assignments, call with the --send argument.\n"
            )
        else:
            sender_email = os.environ.get("SANTA_EMAIL")
            sender_password = os.environ.get("SANTA_PASSWORD")

            if not sender_email or not sender_password:
                raise Exception(
                    "SANTA_EMAIL and SANTA_PASSWORD environment variables must be set to send emails."
                )

            subject = "Your Stocking Stuffer Category Assignment!"
            for participant, category in assignments.items():
                body = config_data["CATEGORY_MESSAGE"].format(
                    participant.name, category
                )
                santa.send_email(
                    sender_email, sender_password, participant.email, subject, body
                )
                click.echo(f"Email sent to {participant.name} <{participant.email}>")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        exit(1)


if __name__ == "__main__":
    cli()
