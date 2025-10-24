import re
from datetime import datetime
from typing import Optional


class UserValidation:
    @staticmethod
    def validate_email(email: Optional[str]) -> bool:
        """
        Validates if the provided email is in a proper format.
        Rules used:
        - not None or empty
        - no spaces
        - contains exactly one @ with non-empty local and domain parts
        - domain must contain at least one dot and a TLD of length >= 2
        - allows letters, digits, dots, underscores, plus, hyphens in local part
        """
        if not email or not isinstance(email, str):
            return False

        email = email.strip()
        if not email:
            return False

        if " " in email:
            return False
        pattern = re.compile(
            r"^[A-Za-z0-9]+[A-Za-z0-9._+\-]*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$",
            re.IGNORECASE,
        )
        return bool(pattern.match(email))

    @staticmethod
    def validate_username(username: Optional[str]) -> bool:
        """
        Validates username (3–20 chars, letters/numbers/underscore only).
        """
        if not username or not isinstance(username, str):
            return False

        username = username.strip()
        if not username:
            return False

        pattern = re.compile(r"^[A-Za-z0-9_]{3,20}$")
        return bool(pattern.fullmatch(username))

    @staticmethod
    def validate_phone_number(phone: Optional[str]) -> bool:
        """
        Validates Egyptian phone number:
        - Accepts 11-digit local numbers starting with 010, 011, 012, 015
        - Accepts 12-digit numbers starting with country code 20 followed by 10,11,12,15
        - Only digits allowed
        """
        if not phone or not isinstance(phone, str):
            return False

        phone = phone.strip()
        if not phone:
            return False

        if not phone.isdigit():
            return False
        pattern = re.compile(r"^(?:01(?:0|1|2|5)\d{8}|20(?:10|11|12|15)\d{8})$")
        return bool(pattern.fullmatch(phone))

    @staticmethod
    def validate_national_id(national_id: Optional[str]) -> bool:
        """
        Validates Egyptian national ID:
        - Exactly 14 digits
        - First digit must be 2 or 3 (century code)
        - Next 2 digits = year, then month (01-12), then day (01-31)
        - Governorate code must be 01-88
        - The date must be a valid calendar date (accounts for leap years)
        """
        if not national_id or not isinstance(national_id, str):
            return False

        national_id = national_id.strip()
        if not national_id:
            return False

        if not national_id.isdigit() or len(national_id) != 14:
            return False


        first_digit = national_id[0]
        if first_digit not in ("2", "3"):
            return False
        year_two = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        century = 1900 if first_digit == "2" else 2000
        full_year = century + year_two
        gov_code = int(national_id[7:9])


        if not (1 <= gov_code <= 88):
            return False
        try:
            datetime(full_year, month, day)
        except ValueError:
            return False

        return True
