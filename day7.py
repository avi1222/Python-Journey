from Quetions import qu

quetions_prompts= [
    "What color rose is?\n(a) Red/Yellow\n(b) Black\n(c) brown\n\n",
    "What color sunflower is?\n(a) Red\n(b) Yellow\n(c) brown\n\n",
    "What color jasmine is?\n(a) Blue\n(b) Black\n(c) white\n\n"
]

quetions = [
    qu(quetions_prompts[0],"a"),
    qu(quetions_prompts[1],"b"),
    qu(quetions_prompts[2],"c")
]

def run_test(quetions):
    score = 0
    for quetion in quetions:
        answer = input(quetion.prompt)
        if  (answer == quetion.answer):
            score+= 1
    print("You scored " + str(score) + " out of " + str(len(quetions_prompts)))

run_test(quetions)
         