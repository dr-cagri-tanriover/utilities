import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))
import urlmon

invalid_urls = [
    "https://www.whynot.org.ua/en/breadboard-projects/NE555-led-flasher-circuit", # 404 Page does not exist
    "https://example.com/not-foundhttps://www.instructables.com/555-Timer-IC-Astable-Multivibrator-Mode-Flashing-LED/", # 404 page does not exist
    "https://www.learningabout-electronics.com/555-timer-monostable-circuit/", # Site cannot be reached
    "https://elonics.org/light-sensor-circuit-using-ldr-and-555-timer-ic/", # 404 not found error
    "https://elonics.org/adjustable-flashing-blinking-led-circuit-using-555-timer-ic/" # 404 not found error
]

valid_urls = [
    "https://www.google.com/",
    "https://www.bbc.co.uk",
    "https://www.intel.com/content/www/us/en/homepage.html",
    "https://www.instructables.com/",
    "https://www.youtube.com/watch?v=K_920yO1c_I", # video not available anymore BUT link valid
    "https://www.youtube.com/watch?v=LwY-rL3741s", # video not available anymore BUT link valid
    "https://www.youtube.com/watch?v=j0_w03B_h_4", # video not available anymore BUT link valid
    "https://www.youtube.com/watch?v=b3a7nO4BqR8", # video not available anymore BUT link valid
    "https://www.youtube.com/watch?v=6y00_N_tJ5g" # video not available anymore BUT link valid
]

def test_url_validity():

    print(f"Testing {len(invalid_urls)} INVALID URLs...")
    for url in invalid_urls:
        assert not urlmon.page_checker.url_valid(url), f"URL should be INVALID: {url}"

    print(f"Testing {len(valid_urls)} VALID URLs...")
    for url in valid_urls:
        assert urlmon.page_checker.url_valid(url), f"URL should be VALID: {url}"

def test_multi_url_validity():

    # Concatenate valid and invaid lists first
    full_list = invalid_urls + valid_urls

    # Call the function under test and capture its output
    result = urlmon.page_checker.multi_url_validation({"candidate_urls": full_list})  # Wrapping full_list in a dictionary as expected by the function

    # Compare result["validated_urls"] to valid_urls[] and report whether they match
    assert set(result["validated_urls"]) == set(valid_urls), "The multi_url_validation function did not return the expected valid URLs."
    print("multi_url_validation function passed the test!")   


##########################################################################################

if __name__ == "__main__":

    #test_url_validity()  # Test 1
    test_multi_url_validity()  # Test 2