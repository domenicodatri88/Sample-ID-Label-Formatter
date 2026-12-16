# 02. Sample ID Label Formatter
# Objective. Create a standardized sample identifier generator using a project code, batch number, and sample
# number.
# Requirements
# • Clean the project code by removing leading/trailing spaces and converting it to uppercase.
# • Validate its length and ensure there are no internal spaces; validate the batch and sample number ranges.
# • Generate an ID with leading zeros, a short code, and the ID length.
# Minimum starting data
# No fixed starting data required.
# Concepts: strings, indexing, slicing, conditionals, conversions

def type_of_samples():
    while True:
        type_of_sample = input("Insert your type of sample. Type T for tissue, C for cancer or B for blood ").lower()
        if type_of_sample not in ("t", "c", "b"):
            print("You have to type T for tissue, C for cancer or B for blood, no other choices accepted")
        else:
            if type_of_sample == "t":
                sample = "TSSE"
            elif type_of_sample == "c":
                sample = "CNCR"
            else:
                sample = "BLOD"

            break

    return sample
def create_date_for_label():
    from datetime import date
    date_of_today = date.today()
    date_of_today = date_of_today.strftime("%Y%b%d")

    return date_of_today

counter = 0
labeler_is_on = True
while labeler_is_on:
    sample_type = type_of_samples()

    counter += 1

    date = create_date_for_label()


    if counter <= 9:
        counter_str = str(counter)
        number_of_sample = "00" + counter_str

    elif counter >= 10 or counter <= 99:
        counter_str = str(counter)
        number_of_sample = "0" + counter_str

    else:
        counter_str = str(counter)
        number_of_sample = counter_str


    sample_label = number_of_sample + "-" + sample_type + "-" + date
    sample_label = sample_label.upper()
    sample_label = "".join(sample_label.split())
    print(f"Your sample type is: {sample_label}")


    while True:
        continue_or_not = input("Do you wish to add another sample? Type Y o N ").lower()
        if continue_or_not == "n":
            print("Thanks! See you tomorrow ")
            labeler_is_on = False
            break
        elif continue_or_not == "y":
            break
        else:
            print("You have to type yes or no")

