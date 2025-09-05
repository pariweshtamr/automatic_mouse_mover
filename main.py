"""
Mouse Mover Script for macOS and Windows
Moves the mouse cursor every 2 minutes for 5 seconds to prevent system sleep/screensaver.
Press Ctrl+C to stop the program.
"""

import time
import random
import platform
import pyautogui


def get_permission_instructions():
    """Get platform-specific permission instructions"""
    system = platform.system().lower()

    if system == "darwin":  # macOS
        return (
            "On macOS, you may need to grant accessibility permissions.\n"
            "If prompted, go to System Preferences > Security & Privacy > Privacy > Accessibility\n"
            "and add Terminal (or your Python interpreter) to the allowed applications."
        )
    elif system == "windows":
        return (
            "On Windows, the script should work without additional permissions.\n"
            "If you encounter issues, try running as administrator."
        )
    else:  # Linux and others
        return (
            "On Linux, you may need to install additional dependencies:\n"
            "For X11: sudo apt-get install python3-tk python3-dev\n"
            "The script should work without additional permissions."
        )


def get_system_info():
    """Get system information for display"""
    system = platform.system()
    version = platform.release()
    return f"{system} {version}"


def move_mouse_for_duration(duration=5):
    """Move mouse randomly for the specified duration (in seconds)"""
    print(f"Moving mouse for {duration} seconds...")

    # Get screen dimensions
    screen_width, screen_height = pyautogui.size()

    start_time = time.time()
    move_count = 0

    while time.time() - start_time < duration:
        # Generate random coordinates within screen bounds
        # Keep some margin from edges to avoid triggering hot corners
        margin = 50
        x = random.randint(margin, screen_width - margin)
        y = random.randint(margin, screen_height - margin)

        # Move mouse smoothly to the new position
        try:
            pyautogui.moveTo(x, y, duration=0.5)
            move_count += 1
            print(f"  Move {move_count}: ({x}, {y})")

            # Small pause between moves
            time.sleep(0.5)

        except pyautogui.FailSafeException:
            print("PyAutoGUI fail-safe triggered. Stopping...")
            return False
        except pyautogui.PyAutoGUIException as e:
            print(f"PyAutoGUI error: {e}")
            return False

    print(f"Completed {move_count} mouse movements")
    return True


def wait_with_countdown(wait_seconds):
    """Wait for specified seconds with countdown display"""
    print(f"Waiting {wait_seconds // 60} minutes until next movement...")

    chunk_size = 10  # Update every 10 seconds

    for i in range(0, wait_seconds, chunk_size):
        remaining = wait_seconds - i

        if remaining >= 60:
            mins = remaining // 60
            secs = remaining % 60
            if secs == 0:
                print(f"  {mins} minute(s) remaining...")
            else:
                print(f"  {mins} minute(s) {secs} second(s) remaining...")
        else:
            print(f"  {remaining} second(s) remaining...")

        # Sleep for the chunk size or remaining time, whichever is smaller
        sleep_time = min(chunk_size, remaining)
        time.sleep(sleep_time)


def main():
    """Main function"""
    try:
        pass
    except ImportError:
        print("Error: pyautogui is not installed.")
        print("Please install it using: pip install pyautogui")
        print("\nFor additional platform-specific dependencies:")
        return

    pyautogui.PAUSE = 0.1
    # pyautogui.FAILSAFE = False

    # Get and display screen dimensions
    system_info = get_system_info()
    screen_width, screen_height = pyautogui.size()

    print("Cross-Platform Mouse Mover")
    print(f"System: {system_info}")
    print(f"Screen size: {screen_width}x{screen_height}")
    print()
    print(get_permission_instructions())
    print()

    print("Mouse Mover started!")
    print("The mouse will move every 2 minutes for 5 seconds.")
    print("Press Ctrl+C to stop the program.\n")

    cycle_count = 0

    try:
        while True:
            cycle_count += 1
            print(f"\n--- Cycle {cycle_count} ---")
            print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")

            # Move mouse for 5 seconds
            success = move_mouse_for_duration(duration=5)

            if not success:
                print("Mouse movement failed. Stopping program.")
                break

            # Wait for 2 minutes (120 seconds) before next cycle
            wait_with_countdown(120)

    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user (Ctrl+C).")
    except pyautogui.FailSafeException:
        print("\nPyAutoGUI fail-safe triggered.")
    except OSError as e:
        print(f"\nOS error: {e}")
    except RuntimeError as e:
        print(f"\nRuntime error: {e}")
    finally:
        print("Mouse mover stopped.")


if __name__ == "__main__":
    main()
