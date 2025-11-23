import os
from click.testing import CliRunner
from unittest.mock import patch
from tinsel.cli import cli


def test_secret_santa_test_pairing(tmp_path):
    config_content = """
PARTICIPANTS:\n  - name: "Nick"\n    email: "nick@example.com"\n    dont_pair:\n      - "Katerina"\n  - name: "Katerina"\n    email: "katerina@example.com"\n    dont_pair:\n      - "John"\n  - name: "John"\n    email: "john@example.com"\n    dont_pair:\n      - "Nick"
MESSAGE: "Hi {},\nYour Secret Santa target is: {} "
"""
    config_file = tmp_path / "test_santa_config.yaml"
    config_file.write_text(config_content)

    runner = CliRunner()
    result = runner.invoke(cli, ["secret-santa", "--config", str(config_file)])

    assert result.exit_code == 0
    assert "Test pairings:" in result.output
    assert (
        "Nick ---> Katerina" in result.output or "Katerina ---> Nick" in result.output
    )


@patch("tinsel.santa.send_email")
def test_secret_santa_send_email(mock_send_email, tmp_path):
    config_content = """
PARTICIPANTS:\n  - name: "Nick"\n    email: "nick@example.com"\n    dont_pair:\n      - "Katerina"\n  - name: "Katerina"\n    email: "katerina@example.com"\n    dont_pair:\n      - "John"\n  - name: "John"\n    email: "john@example.com"\n    dont_pair:\n      - "Nick"
MESSAGE: "Hi {},\nYour Secret Santa target is: {} "
"""
    config_file = tmp_path / "test_santa_config.yaml"
    config_file.write_text(config_content)

    runner = CliRunner()
    with patch.dict(
        os.environ, {"SANTA_EMAIL": "test@example.com", "SANTA_PASSWORD": "password"}
    ):
        result = runner.invoke(
            cli, ["secret-santa", "--config", str(config_file), "--send"]
        )

    assert result.exit_code == 0
    assert "Email sent to" in result.output
    assert mock_send_email.called
    assert mock_send_email.call_count == 3  # Three participants, three emails


@patch("tinsel.santa.send_email")
def test_secret_santa_send_email_no_env_vars(mock_send_email, tmp_path):
    config_content = """
PARTICIPANTS:\n  - name: "Nick"\n    email: "nick@example.com"\n    dont_pair:\n      - "Katerina"\n  - name: "Katerina"\n    email: "katerina@example.com"\n    dont_pair:\n      - "John"\n  - name: "John"\n    email: "john@example.com"\n    dont_pair:\n      - "Nick"
MESSAGE: "Hi {},\nYour Secret Santa target is: {} "
"""
    config_file = tmp_path / "test_santa_config.yaml"
    config_file.write_text(config_content)

    runner = CliRunner()
    result = runner.invoke(
        cli, ["secret-santa", "--config", str(config_file), "--send"]
    )

    assert result.exit_code == 1
    assert (
        "SANTA_EMAIL and SANTA_PASSWORD environment variables must be set to send emails."
        in result.output
    )
    assert not mock_send_email.called


@patch("tinsel.santa.send_email")
def test_assign_categories_send_email(mock_send_email, tmp_path):
    config_content = """
PARTICIPANTS:
  - name: "Nick"
    email: "nick@example.com"
    dont_pair:
      - "Katerina"
  - name: "Katerina"
    email: "katerina@example.com"
    dont_pair:
      - "John"
  - name: "John"
    email: "john@example.com"
    dont_pair:
      - "Nick"
CATEGORIES:
  - "Tech Gadgets"
  - "Cozy Comforts"
  - "Gourmet Treats"
MESSAGE: "Hi {},\nYour Secret Santa target is: {} "
CATEGORY_MESSAGE: "Hi {},\nYour category is: {} "
"""
    config_file = tmp_path / "test_santa_config.yaml"
    config_file.write_text(config_content)

    runner = CliRunner()
    with patch.dict(
        os.environ, {"SANTA_EMAIL": "test@example.com", "SANTA_PASSWORD": "password"}
    ):
        result = runner.invoke(
            cli, ["assign-categories", "--config", str(config_file), "--send"]
        )

    assert result.exit_code == 0
    assert "Email sent to" in result.output
    assert mock_send_email.called
    assert mock_send_email.call_count == 3  # Three participants, three emails


def test_assign_categories_test_assignment(tmp_path):
    config_content = """
PARTICIPANTS:
  - name: "Nick"
    email: "nick@example.com"
    dont_pair:
      - "Katerina"
  - name: "Katerina"
    email: "katerina@example.com"
    dont_pair:
      - "John"
  - name: "John"
    email: "john@example.com"
    dont_pair:
      - "Nick"
CATEGORIES:
  - "Tech Gadgets"
  - "Cozy Comforts"
  - "Gourmet Treats"
MESSAGE: "Hi {},\nYour Secret Santa target is: {} "
CATEGORY_MESSAGE: "Hi {},\nYour category is: {} "
"""
    config_file = tmp_path / "test_santa_config.yaml"
    config_file.write_text(config_content)

    runner = CliRunner()
    result = runner.invoke(cli, ["assign-categories", "--config", str(config_file)])

    assert result.exit_code == 0
    assert "Category Assignments:" in result.output
    assert "Nick ->" in result.output
    assert "Katerina ->" in result.output
    assert "John ->" in result.output
    assert any(
        cat in result.output
        for cat in ["Tech Gadgets", "Cozy Comforts", "Gourmet Treats"]
    )
