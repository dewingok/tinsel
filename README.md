# Tinsel

Tinsel is a Python CLI tool for organizing holiday gift exchanges, specifically Secret Santa assignments and stocking stuffer category assignments.

## Features

- **Secret Santa Assignment**: Randomly assigns Secret Santas among participants, respecting "don't pair" rules.
- **Stocking Stuffer Category Assignment**: Assigns participants to predefined stocking stuffer categories.
- **Email Notifications**: Optionally sends assignment details to participants via email.

## Development Setup

This project uses [Poetry](https://python-poetry.org/) for dependency management.

### 1. Install Dependencies

```bash
poetry install
```

This will create a virtual environment and install all the packages listed in `pyproject.toml`.

### 2. Activate the Virtual Environment

```bash
poetry shell
```

## Configuration

Both `secret-santa` and `assign-categories` commands rely on a YAML configuration file (e.g., `santa_config.yaml`).

### `santa_config.yaml` Example

```yaml
PARTICIPANTS:
  - name: "Dog Man"
    email: "dogman@petey.com"
    dont_pair:
      - "Petey"
      - "Li'l Petey"
  - name: "Petey"
    email: "petey@dogman.com"
    dont_pair:
      - "Dog Man"
      - "Sarah Hatoff"
  - name: "Li'l Petey"
    email: "lilpetey@dogman.com"
    dont_pair:
      - "Petey"
      - "Dog Man"
  - name: "Sarah Hatoff"
    email: "sarah@dogman.com"
    dont_pair:
      - "Chief"
  # ... more participants

CATEGORIES:
  - "Chew Toys"
  - "Art Supplies"
  - "Books"
  - "Fishy Snacks"
  # ... more categories

MESSAGE: "Woof woof, {}! 🐾
  It's time for the annual Secret Santa Paws-ty! Your mission, should you choose to sniff it out, is to find the purr-fect gift for your designated pal!
  Your Secret Santa target is:
  ✨ {} ✨
  Keep it a secret – no barking out the details! 🎄
  Happy hunting and good luck! If you need any ideas or have any questions, just howl at the moon or send a message to the Chief.
  Happy gifting,
  Dog Man - The Top Dog Coordinator 🎁
  Your Officially Awesome Secret Santa Organizer
"

CATEGORY_MESSAGE: "Hey there, {}!
  Great news! You've been assigned a stocking stuffer category for this year's festivities.
  Your category is: ✨ {} ✨
  Happy shopping, and don't forget to be a good boy/girl!"
```

### Environment Variables

To send emails, you must set the following environment variables:

- `SANTA_EMAIL`: The email address from which to send the assignments.
- `SANTA_PASSWORD`: The app password for the `SANTA_EMAIL` account (if using Gmail, you'll need to generate an app password).

## Usage

Activate the Poetry shell before running commands:

```bash
poetry shell
```

### Secret Santa Assignment

To generate Secret Santa pairings (without sending emails):

```bash
poetry run tinsel secret-santa --config santa_config.yaml
```

To generate pairings and send emails to participants:

```bash
poetry run tinsel secret-santa --config santa_config.yaml --send
```

### Stocking Stuffer Category Assignment

To generate category assignments (without sending emails):

```bash
poetry run tinsel assign-categories --config santa_config.yaml
```

To generate assignments and send emails to participants:

```bash
poetry run tinsel assign-categories --config santa_config.yaml --send
```

## Linting and Formatting

We use [Ruff](https://docs.astral.sh/ruff/) for both linting and formatting.

### Check for Issues

```bash
poetry run ruff check .
```

### Fix Issues

```bash
poetry run ruff format .
poetry run ruff check . --fix
```

## Testing

Run the test suite using `pytest`:

```bash
poetry run pytest
```
