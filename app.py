from flask import Flask, render_template, request
import time

app = Flask(__name__)

# --------------------------------------------------
# RABIN-KARP SEARCH FUNCTION
# --------------------------------------------------

def rabin_karp_search(text_data, pattern_data,
                       alphabet_size=256, prime_number=101):

    text_length = len(text_data)
    pattern_length = len(pattern_data)

    pattern_hash = 0
    text_hash = 0

    hash_multiplier = pow(
        alphabet_size,
        pattern_length - 1
    ) % prime_number

    found_positions = []

    total_hash_checks = 0
    total_character_checks = 0

    # Initial Hash Values
    for i in range(pattern_length):

        pattern_hash = (
            alphabet_size * pattern_hash +
            ord(pattern_data[i])
        ) % prime_number

        text_hash = (
            alphabet_size * text_hash +
            ord(text_data[i])
        ) % prime_number

    # Sliding Window
    for shift in range(text_length - pattern_length + 1):

        total_hash_checks += 1

        if pattern_hash == text_hash:

            total_character_checks += 1

            if text_data[
                shift:shift + pattern_length
            ] == pattern_data:

                found_positions.append(shift)

        if shift < text_length - pattern_length:

            text_hash = (
                alphabet_size *
                (
                    text_hash -
                    ord(text_data[shift]) *
                    hash_multiplier
                )
                +
                ord(text_data[shift + pattern_length])
            ) % prime_number

            if text_hash < 0:
                text_hash += prime_number

    return (
        found_positions,
        total_hash_checks,
        total_character_checks
    )


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/", methods=["GET", "POST"])

def home():

    result = None

    if request.method == "POST":

        text = request.form["text"]
        pattern = request.form["pattern"]

        start_time = time.perf_counter_ns()

        (
            positions,
            hash_checks,
            character_checks
        ) = rabin_karp_search(text, pattern)

        end_time = time.perf_counter_ns()

        execution_time = (
            end_time - start_time
        )

        result = {
            "positions": positions,
            "occurrences": len(positions),
            "hash_checks": hash_checks,
            "character_checks": character_checks,
            "execution_time": execution_time
        }

    return render_template(
        "index.html",
        result=result
    )


app = app

if __name__ == "__main__":
    app.run(debug=True)