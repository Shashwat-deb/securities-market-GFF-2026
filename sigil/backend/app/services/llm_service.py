import json

def generate_mock_obligations(text: str):
    return [
        {
            "clause_reference": "Section 4.1",
            "source_text": "Brokerages must settle client funds and securities every 30 or 90 days depending on client opt-in.",
            "plain_english_draft": "Flag any account where the last settlement date exceeds the client's chosen opt-in cycle (30 or 90 days), unless the account is under active dispute.",
            "confidence": 0.95,
            "proposed_rule": {
                "condition": "last_settlement_date < (current_date - opt_in_cycle) AND dispute_flag == false",
                "action": "flag"
            }
        },
        {
            "clause_reference": "Section 4.2",
            "source_text": "Accounts with missing KYC must be suspended.",
            "plain_english_draft": "Flag accounts with missing KYC documents.",
            "confidence": 0.55,
            "proposed_rule": {
                "condition": "kyc_status == 'missing'",
                "action": "suspend" # Will be rejected by validation
            }
        }
    ]

def validate_rule_action(rule_logic_str: str) -> bool:
    try:
        rule = json.loads(rule_logic_str)
        if rule.get("action") != "flag":
            return False
        return True
    except:
        return False
