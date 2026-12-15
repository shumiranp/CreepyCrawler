# ##Alr lets start then
#
#          /////////////////////             -----------------
#       ///////*767////////////////          OS: Pop!_OS 24.04 LTS x86_64
#     //////7676767676*//////////////        Host: Cyborg 15 A13VF (REV:1.0)
#    /////76767//7676767//////////////       Kernel: Linux 7.2.15-76070215-generic
#   /////767676///*76767///////////////      Uptime: 2 mins
#  ///////767676///76767.///7676*///////     Packages: 4 (appimage), 3278 (dpkg), 38 (flatpak-user), 21 (snap)
# /////////767676//76767///767676////////    Shell: bash 5.2.21
# //////////76767676767////76767/////////    Display (CMN1521): 1920x1080 @ 1.5x in 16", 144 Hz [Built-in]
# ///////////76767676//////7676//////////    Desktop Environment: GNOME 46.0
# ////////////,7676,///////767///////////    Window Manager: Mutter (X11)
# /////////////*7676///////76////////////    WM Theme: ReVista-dark
# ///////////////7676////////////////////    Theme: ReVista-dark [GTK2/3/4]
#  ///////////////7676///767////////////     Icons: Pop [GTK2/3/4]
#   //////////////////////'////////////      Font: Noto Sans Brahmi (11pt) [GTK2/3/4]
#    //////.7676767676767676767,//////       Cursor: Kitty (64px)
#     /////767676767676767676767/////        Terminal: cosmic-term 1.12.0
#       ///////////////////////////          Terminal Font: Noto Sans Mono (14px)
#          /////////////////////             CPU: 13th Gen Intel(R) Core(TM) i7-13620H (12+4) @ 4.90 GHz
#              /////////////                 GPU 1: NVIDIA GeForce RTX 4060 Laptop GPU [Discrete]
#                                            GPU 2: Intel UHD Graphics @ 1.50 GHz [Integrated]
#                                            Memory: 9.91 GiB / 31.05 GiB (32%)
#                                            Swap: 0 B / 24.00 GiB (0%)
#                                            Disk (/): 1.13 TiB / 1.30 TiB (87%) - ext4
#                                            Disk (/recovery): 3.37 GiB / 3.99 GiB (84%) - vfat
#                                            Local IP (wlan0): 192.168.4.50/22
#                                            Battery (BIF0_9): 98% [AC Connected]
#                                            Locale: en_US.UTF-8

# Main.py
#
# What's gonna happen here?
#
# probably "get" your info
# Other programs classes, whatever...
#
# Hm...
#
# It's not java where I can overload a constructor no?
#
# But I CAN store data as a type of class? Or named tuple? No classes would be better no?
#
# Alr....
#
# **\\
#
# Main.py needs what?
#
# A way to input into
#
# A way to store it
# AND
#
# keep "profiles" (eventually) yeah?



##INital structure should be a
# Creepy-Crawlers/
# │
# ├── main.py
# │
# ├── models/
# │   ├── __init__.py
# │   ├── profile.py
# │   ├── identifier.py
# │   └── finding.py
# │
# ├── managers/
# │   ├── __init__.py
# │   ├── profile_manager.py
# │   └── storage_manager.py
# │
# ├── database/
# │   └── creepy_crawlers.db
# │
# └── tests/

#Been a while since I've used Python the coding language... I mean I've used another...

#Profile should be more like... hmmm
# profiles
#    |
#    +---- identifiers
#    |
#    +---- investigations
#                 |
#                 +---- findings

#Looks about right

#Profiles represent people
# Profile: My personal footprint

#
#     Name
#     Emails
#     Phone numbers
#     Usernames


# main.py

from managers.profile_manager import ProfileManager


def display_menu():

    print("\n===== CREEPY CRAWLERS =====")
    print("1. Create profile")
    print("2. List profiles")
    print("3. Select profile")
    print("4. Manage selected profile identifiers")
    print("5. Exit")


def main():

    profile_manager = ProfileManager()

    while True:

        display_menu()

        choice = input("\nSelection: ").strip()

        if choice == "1":

            name = input("Profile name: ").strip()

            if not name:
                print("Name cannot be empty.")
                continue

            profile_manager.create_profile(name)

        elif choice == "2":

            profile_manager.list_profiles()

        elif choice == "3":

            profile_id = input("Profile ID: ").strip()

            profile_manager.select_profile(profile_id)

        elif choice == "4":

            if profile_manager.selected_profile is None:
                print("Select a profile first.")
                continue

            while True:
                print(f"\n===== {profile_manager.selected_profile.name} =====")
                print("1. Add identifier")
                print("2. List identifiers")
                print("3. Back")
                action = input("Selection: ").strip()

                if action == "1":
                    identifier_type = input("Type (email, phone, username, etc.): ").strip()
                    value = input("Value: ").strip()
                    profile_manager.add_identifier(identifier_type, value)
                elif action == "2":
                    profile_manager.list_identifiers()
                elif action == "3":
                    break
                else:
                    print("Invalid selection.")

        elif choice == "5":

            print("Shutting down Creepy Crawlers.")
            break

        else:

            print("Invalid selection.")


if __name__ == "__main__":
    main()
