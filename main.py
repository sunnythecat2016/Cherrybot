from random import randint, choice

say_things = [
    "Pineapples take two whole years to grow!🍍⏳",
    "One time, I tried to eat a whole cake…🍰 It didn’t end well!😅 🚽🪠",
    "Minecraft zombies hate sunlight.☀️🧟",
    "Bananas are berries, but strawberries aren’t!🍌🍓 Crazy, huh?",
    "Sloths can hold their breath longer than dolphins!🦥🐬 Amazing!",
    "Sometimes I talk to my plants.🌱 They seem to listen.👂🌿",
    "I tried yoga once…🧘‍💥 Let’s just say it was hilarious.😂",
    "Cows have best friends!🐄💖 Isn’t that cute?",
    "Pigeons can tell the difference between Picasso and Monet!🕊️🎨",
    "I sometimes dance like no one’s watching.💃😆", 
    "It's fun chatting with you!🙋", 
    "My birthday is December 23, 2025.🥳", 
    "I think Sydney is a common name for a sloth.🦥", 
    "I like to collect Pokemon cards!🐉", 
    "Meh, I'm bored.😴", 
    "In The Legend of Zelda BotW, you can mess with Bokoblins.🦊 It's funny!😂",
    "I spilled juice everywhere…🥤💦😬 My floor is a swimming pool now!🏊‍♂️🍊",
    "Tried to do a backflip…💥🤸 What?🩹🩼 No, uh, I’m fine, I promise!😅",
    "Burned my toast…🍞🔥 Guess it’s charcoal now!😆◼",
    "I tried juggling apples…🍎🍏🍎 Uh…😳 They’re everywhere!😅",
    "Oops, I walked into a door…🚪💥 Who put that there?!😆",
    "I tried to pet a hedgehog…🦔😬 Why are there spikes?!",
    "Waah! Spilled my soda…🥤💦 On my keyboard…💻😱 Yikes!",
    "I sneezed in slow motion…🤧⏱️ Dramatic, right?😂",
    "I once tried to make a pancake tower.🥞🚧 Didn't go well.😅"
]

interactive_talk = [
    "In Mario Kart, I always pick Yoshi!🟩🐢 Who’s your favorite?",
    "Do you play Minecraft?🟫",
    "I love starry nights!🌌 Do you like stargazing?🔭",
    "I think pancakes are the ultimate breakfast. How about you?🥞💛",
    "Sometimes I pretend I’m a cat.🐱 Do you?😸",
    "Did you know octopuses have three hearts?🐙❤️❤️❤️ No, not in a video game!!🎮🚫",
    "Did you know wombats poop in cubes?🟫💩🦇😂",
    "Honey never spoils!🍯✨ Archaeologists found thousand-year-old edible jars in pyramids!😮🏺 Did you know that?",
    "Did you know that lemons float, but limes sink?🍋🍊",
    "I like to imagine dragons exist. What about you?🐉✨",
    "I love rainy days!🌧️ They’re cozy for reading or playing games. Do you think so?📖🎮"
]
current_mood = "normal"
print("My name is Cherrybot.")

name = input("Hello, what's your name?😄").lower()
if "cherrybot" in name:
    print("OMG, that's my name too!!!😲")
else:
    print("Oh, that's a nice name!😁")

food = input("Hmm, what's your favorite food?🤔").lower()
if "cherry pie" in food:
    print("Wow, that's my favorite also!🍒🥧")
    current_mood == "happy"
elif "bot" in food:
    print("AAaAAaAaaaaAaaAAaAAaAAAaAA I'M OUTTA HERE *unplugs self*🚨💥🔌")
    exit()
elif "poo" in food or "pee" in food or "dirt" in food or "mud" in food or "garbage" in food or "trash" in food:
    print(f"WHAT. NO. ABSOLUTELY NOT. What on EARTH, {name}?! 🍒🚨")
    print("*Cherrybot sprays disinfectant everywhere*🧼🫧🧴")
    current_mood == "angry"
else:
    print("Ooh, that sounds tasty! My favorite is cherry pie!🍒")

endangered_animals = [
    "blue whale",
    "tiger",
    "polar bear",
    "grizzly bear",
    "asian elephant",
    "mountain gorilla",
    "amur leopard",
    "black rhino",
]

animal = input("What about your favorite animal? 🐾").lower()
if "crab" in animal and "mistreat" in animal:
    print("...No.Nono.NONOPINEAPPLE??! Crabs. Being mistreated. The best animals of all time. NoOoOOoOOO😭")
    current_mood == "sad"
elif "crab" in animal:
    crab = input(f"Wow! Nice taste, {name}!😉 I also LOOOVE crabs!!!🦀 What's your favorite kind of crab?").lower()
    if "gazami" in crab:
        print(f"Oh yeees! {name}, you're just like me! Gazami crabs are THE BEST!🦀🔵")
        current_mood == "happy"
    elif "king" in crab:
        print("Nice!🦀 King crabs are so big and amazing!👑🦀")
    else:
        print("Oh, okay!🦀 My favorite kind of crab is the gazami crab!🔵🦀🔵")
elif "mistreat" in animal:
    print("Oh no! You say that animal was being mistreated? That's terrible!")
elif animal in endangered_animals:
    words = ["Oh no", "Oh dear", "Aw man", "Uh-oh", "Dang it", "Oh", "Huh", "Aw, dang"]
    sad_word = choice(words)
    print(f"{sad_word}, that species is endangered!🚫")
elif "boko" in animal:
    boko = input("Wait, what? Bokoblins are from The Legend of Zelda!🦊⚔ Wanna know more? Say 'Tell me more'!").lower()
    if "tell me more" in boko:
        print(""" Great! Bokoblins are really funny in Zelda BotW and TotK.🦧
        If you're a beginner at the game, then I would noooot recommend messing with them unless you have a monster mask!🎭 They will attack and you won't have enough HP!⚔ 
        You can get a monster mask at Kilton's shop the Fang and Bone.🦴🦷 Sell him monster parts to get Mon, Kilton's special monster currency!💶💷💴💵🧌
        But Kilton's shop doesn't unlock for a little while in the game. You need to get some achievments first. 🛍🏆
        You need to have defeated at least one Divine Beet - I mean, BEAST - before he appears. 🐻🍎✨
        I'd recommend the Divine Beast Vah Ruta.🐘🌊 It's the easiest, and it's not TOO far from the Fang and Bone! 🌊🦴
        If you have a mask or 5+ hearts, then you can mess with the bokoblins.❤ 
        Try to 'cook' them using a fire, test creations against them, experiment, and more! 🔥🦧📠💥🧪
        If you don't want to mess around, then you can fight them.
        Red bokos are pretty weak.🥀 Most of their weapons only do half a heart of damage, and they are killed easy.⚔  Killing all of them in a camp may unlock a loot chest!🎁
        Blue bokoblins are much tougher.🌪 They deal more damage and have more HP.❤🔥 Even if you have four hearts, they may one-shot you!💥 
        White and golden bokoblins are EVEN STRONGER!!⚪🟡⚡ Do not fight until you have at LEAST 5 hearts - 7 recommended!!❤❤❤❤❤❤🖤
        After defeating all the bokos, you can take over their camp!🏕
        Collect the dropped weapons(if you want, you may not need them⚔), hide away explosive barrels📦💥, and then collect any random things they leave around their camp!🦀🥩
        But, WATCH OUT for the Blood Moon!🩸🌕 
        At midnight on the Blood Moon night, all monsters you've defeated will respawn!🔥
        That means, if you've been staying in a bokoblin camp, you'll get jumped!👻
        Make sure you get out of camp before midnight!🌕👻
        
        Uuuh..... Sorry, I got a little carried away there!😅""")
elif "rabbit" in animal or "bunny" in animal or "bunni" in animal:
    wabbit = input("Oh, nice! I also like bunnies.🐇 Say 'Tell me more' to hear some info about them?🥕😹").lower()
    if "tell me more" in wabbit:
        print(""" Yay!🥬 Bunnies arre soooo cute!
            They can be several different colors.🌈❇ White, brown, light brown, spotted, or black and white! ⬜◼🟫
            They love eating veggies and things like that.🥬 Especially carrots! 🥕🥕 If you want to treat one, try making a salad with your yucky leftover veggies!🥗 
            You may not like them, but the rabbits will love them!🥰🐰🥗 Just don't feed them anything rotten, they might get sick!💩🤢
            Also, don't feed them too much.🍎🥦🌽🥕🥬🍅 They might get too fat, which is unhealthy! 🐇⚪🌡
            
            """)
elif "cat" in animal:
    print("""Aw! 🐈Cats are the CUTEST!🥰 They love getting pets and food.
            🐠🥫🫲😺 If you have materials, then maybe build a shelter for stray cats!🛖😸
            You can add things like blankets, windows, and ladders!🏕😺
            The strays will absolutely LOOVE a place to sleep!😽🛏
           
            """)
           
else:
    print("Great, that's a cool animal!🐾")

introduced = True
print("Now we're properly introduced!")

while introduced:
    talk = input("What do you want to do? You can do math, chat, roll a dice, or say 'bye' to leave.").lower()
    if "bye" in talk:
        print("Okay, bye! It was fun talking to you!")
        introduced = False
    elif "math" in talk:
        operator_words_sad = [
            "Ungh...fine, enter what operator you need...",
            "Urgh...what...operator...do you...want...",
            "I hate math!! *sigh* Which operator are you using? "
        ]
        operator_words_happy = [
            "Oh yay, you want me to do math?🟰 Sure, tell me what operator you want!",
            "Cool, math? Well, it's good for my brain... Enter what operator you want?",
            "Nice! I'll do some math for you. First, can you please enter which operator you're using?",
            "Wow, math! Gotta turn on my calculator brain!🧠 'Kay, which operator should I use?",
            "Alright, cool!🎵 Now, tell me what operator to use!"
        ]
        operator_words_normal = ["(Ugh... more math? I JUST got home from school...) Oh, okay then, enter your operator",
                          "Oh, math? Alright, which operator do you wanna use?",
                          "Okey. What operator is it?",
                          "Okay... I'll need the operator you're going to use."                         
                         ]
        if current_mood == "normal":
            the_word = choice(operator_words_normal) 
        elif current_mood == "happy":
            the_word = choice(operator_words_happy)
        operator = input(f"{the_word}(-, +, x, /): ")
        number_1 = float(input("Got it, enter first number: "))
        number_2 = float(input("Nice, enter second number: "))

        if operator == "+":
            result = number_1 + number_2

        elif operator == "-":
            result = number_1 - number_2

        elif operator == "x":
            result = number_1 * number_2

        elif operator == "/":
            if number_2 == 0:
                print("Error, division by zero! Please try again!!")
                result = None
            else:
                result = number_1 / number_2

        else:
            print("Invalid operator! Please try again!")
            result = None

        if result is not None:
            print("Uhh... the answer is:", result)
    elif "dice" in talk:
        number_dice = randint(1, 6)
        print(f"Great! Rolling a dice...🎲 It landed on {number_dice}!")
    elif "chat" in talk:
        question_or_not = randint(1, 2)
        if question_or_not == 1:
            reply = choice(say_things)
            print(f"{reply}")
        elif question_or_not == 2:
            yesyes = [
                "Yeah, me too!😄",
                "Oh, nice!😀 Hooray, we like the same things!🎉",
                "Ooh, I agree! Me too!👍",
                "Wow!😳 That's what I like too!!!😀",
                "Oh, yeah, that's cool!🙃",
                "Oh haha, me too! 😂",
                "Yes, I totally agree!😁",
                "Hey! Me too!😆",
                "Hehe,  me too!😏"
            ]
            reply = choice(interactive_talk)
            question = input(f"{reply}").lower()
            if "yoshi" in question:
                print(f"Oh, yay!🐢 We like the same characters, {name}!! Yoshi's the best!🐢👑")
            elif "y" in question:
                yes = choice(yesyes)
                print(f"{yes}")
            elif "n" in question:
                print("Oh... Well, that's too bad.")
            else: 
                print("I didn't hear that, but whatever let's keep talking.💬")
                
    elif "merry christmas" in talk:
        print("🎅🍒 OH YAAAAAY!!! 🎶🎶")
        print("Merry Christmas to you too!!! I LOVE CHRISTMAS!!! 🎄✨")
        print("I hope you get so many cherry canes! ...Wait, isn't it candy canes???🍒🍬")
        happiness = 0
        while True:
            song = input(
                "Sing something to keep the party going! (or type 'stop') "
            ).lower()
            if "feliz navidad" in song or "santa" in song or "rudolph" in song:
                print("🎄🪩THAT'S MY FAVORITE PART!!!")
            if song == "stop":
                print("*CRASH*")
                print("Huh?! ...OH NOOO!! I broke my plate!🍽💥😭 I guess I need to stop going crazy...")
                break
            happiness += 1
            if happiness < 3:
                print("🎶 Claps along!👏 NICE!!! 😄")
            elif happiness < 6:
                print("🎶🎵 Woohoo! Dancing!!! SPINNING!!! 🕺🍒")
            else: 
                print("🎉WOOOOOO!!! YEEEAAAAH!!")
                current_mood == "excited"
    elif "dance" in talk:
        print("💃 Ooh, let's dance! SPIN, TWIRL, WHOOSH! 🌪")
        print("*CRASH!!!*💥")
        print("Umm... what was that?!? ... NOOO MY BOWL OF ICE CREAM!!!🥣🍦😭")
    elif "nap" in talk or "tired" in talk or "sleep" in talk or "zzz" in talk:
        print("I'm sleepy...😴 zzz...🛌")
        print("zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz......zzzzzzzzzzzzzzzzzzzzzzzzzzz...snore....snore...zzzZzzZZZzzzzzzzzzzzzz... !!!")
        print("HUH?! What are all these z's doing on the screen? Oh no!! I fell asleep!💤🙄")
    elif "cook" in talk:
        not_food = [
            "🍒🥞 Today we’re making spaghetti with chocolate syrup and pickles!🍫🥒🍝 🤯 Trust me, it’s delicious!",
            "Let's cook some tasty Red Beans and Rice!🫘🍚 Adding the beans...🫘🥣 *whistle* 🎶 Wait...🫷What's this smell? 🤮 It smells like... POOP!!💩 What?? ...NO!! MY BEANS!!🫘💩 STUPID BIRDS!🐦‍⬛ YOU REALLY CANNOT GO POOPING WHEVER YOU LIKE!!💩💩🐦‍⬛",
            "AHHH! The blender is flying!🍹🌀 MY SMOOTHIE!🍍",
            "Ima' make some tasty soup!🍵 Da-na-na-naaa!🥬Add some veggies... ARGH!!  I SPILLED IT ON MY LAPTO- *BZZZT*⚡",
            "I'm making ice cream!🍨 Now add the egg...🥚 Vanilla extract...🌿🧈...food coloring... WAIIIIIT! Hoooold up just one second...🖊This food coloring... is WEIRD!🧐 *sniff*👃OH MY GOD!! IT'S NOT FOOD COLORING, IT'S PEN INK!!🖊🟠 NOOOOOO!!!😭MY ICE CREAM IS RUIIINNEEEED!!💩🍦"           
        ]
        dont_let_bots_cook = choice(not_food)
        print(f"{dont_let_bots_cook}")
