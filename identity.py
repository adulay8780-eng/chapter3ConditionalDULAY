total_score = input('Enter total score (0-100):' )
try:
    check_input = int(total_score)

    if check_input >= 90 :
        print('Grade A')
    elif check_input >= 80 :
        print('Grade B')
    elif check_input >= 70 :
        print('Grade C')
    elif check_input < 70 :
        print ('Grade Needs Improvement')

except :
        print('Mali ngaa')

