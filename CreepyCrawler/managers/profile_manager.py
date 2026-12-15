"""Operations for creating and selecting profiles."""

from models.profile import Profile
from models.identifier import Identifier
from managers.storage_manager import StorageManager


class ProfileManager:
    def __init__(self, storage_manager=None):
        self.storage = storage_manager or StorageManager()
        self.selected_profile = None

    def create_profile(self, name):
        name = name.strip()
        if not name:
            print("Name cannot be empty.")
            return None

        profile = Profile(name=name)
        self.storage.save_profile(profile)
        print(f"Created profile '{profile.name}' (ID: {profile.profile_id}).")
        return profile

    def list_profiles(self):
        profiles = self.storage.get_profiles()
        if not profiles:
            print("No profiles yet.")
            return profiles

        print("\nProfiles:")
        for profile in profiles:
            selected = " (selected)" if self.selected_profile and profile.profile_id == self.selected_profile.profile_id else ""
            print(f"- {profile.name} | ID: {profile.profile_id}{selected}")
        return profiles

    def select_profile(self, profile_id):
        profile = self.storage.get_profile(profile_id.strip())
        if profile is None:
            print("Profile not found.")
            return None

        self.selected_profile = profile
        print(f"Selected profile '{profile.name}'.")
        return profile

    def add_identifier(self, identifier_type, value):
        if self.selected_profile is None:
            print("Select a profile first.")
            return None
        value = value.strip()
        identifier_type = identifier_type.strip().lower()
        if not value or not identifier_type:
            print("Identifier type and value cannot be empty.")
            return None

        identifier = Identifier(value=value, identifier_type=identifier_type)
        self.storage.save_identifier(self.selected_profile.profile_id, identifier)
        self.selected_profile.add_identifier(identifier)
        print(f"Added {identifier.identifier_type} to '{self.selected_profile.name}'.")
        return identifier

    def list_identifiers(self):
        if self.selected_profile is None:
            print("Select a profile first.")
            return []
        identifiers = self.storage.get_identifiers(self.selected_profile.profile_id)
        self.selected_profile.identifiers = identifiers
        if not identifiers:
            print(f"No identifiers saved for '{self.selected_profile.name}'.")
            return identifiers

        print(f"\nIdentifiers for '{self.selected_profile.name}':")
        for identifier in identifiers:
            status = "verified" if identifier.verified else "unverified"
            print(f"- {identifier.identifier_type}: {identifier.value} ({status})")
        return identifiers
