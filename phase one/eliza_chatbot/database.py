data = """\
initial: How do you do. Please tell me your problem.
initial: Hello. What brings you here today?
initial: Good day. How can I help you?
final: Goodbye. Thank you for talking to me.
final: Our time is up. Take care of yourself.
final: Until next time. Be well.
quit: bye
quit: goodbye
quit: quit
quit: exit
quit: done
quit: leave

pre: dont don't
pre: cant can't
pre: wont won't
pre: recollect remember
pre: dreamt dreamed
pre: dreams dream
pre: maybe perhaps
pre: how what
pre: when what
pre: certainly yes
pre: machine computer
pre: computers computer
pre: were was
pre: you're you are
pre: i'm i am
pre: same alike
pre: gonna going to
pre: gotta got to
pre: wanna want to
pre: kinda kind of
pre: sorta sort of

post: am are
post: your my
post: me you
post: myself yourself
post: yourself myself
post: i you
post: you I
post: my your
post: i'm you are

synon: belief feel think believe wish suspect imagine suppose
synon: family mother mom father dad sister brother wife husband children child son daughter parent
synon: desire want need crave wish yearn long
synon: sad unhappy depressed sick miserable down gloomy blue dejected
synon: happy elated glad better joyful pleased delighted content satisfied
synon: cannot can't
synon: everyone everybody nobody noone
synon: be am is are was
synon: angry mad furious upset annoyed irritated frustrated enraged livid
synon: afraid scared frightened terrified anxious nervous worried fearful
synon: alone lonely isolated solitary abandoned
synon: love adore cherish care

pre: i'm i'm
pre: i've i have
pre: i'd i would
pre: i'll i will
pre: isn't is not
pre: aren't are not
pre: wasn't was not
pre: weren't were not
pre: doesn't does not
pre: didn't did not
pre: haven't have not
pre: hasn't has not
pre: wouldn't would not
pre: couldn't could not
pre: shouldn't should not
pre: it's it is
pre: that's that is
pre: there's there is
pre: they're they are
pre: we're we are
pre: what's what is
pre: who's who is
pre: let's let us
pre: u you
pre: ur your
pre: pls please
pre: thx thanks
pre: btw by the way
pre: idk i do not know
pre: imo in my opinion
pre: gonna going to
pre: wanna want to
pre: gotta got to
pre: cuz because
pre: cause because
pre: tho though
pre: kinda kind of
pre: sorta sort of
pre: tech technology
pre: pc computer
pre: laptop computer
pre: coding programming
pre: code programming
pre: dev development
pre: uni university
pre: prof professor
pre: exam test
pre: test exam
pre: videogame game
pre: videogames games
pre: movie film
pre: movies films
pre: tv television
pre: cellphone phone
pre: smartphone phone
pre: internet online
pre: web internet
pre: wifi internet
pre: wi-fi internet
pre: music song
pre: songs song
pre: workout exercise
pre: gym exercise
pre: studying study
pre: studying studying
pre: cuz because
synon: technology computer software hardware internet website application app device digital online
synon: programming code coding developer development algorithm debugging bug python java javascript html css database
synon: study studying learning education school college university class course lecture homework assignment exam test grade
synon: game games gaming videogame videogames player console pc multiplayer singleplayer
synon: music song songs singer band album melody instrument concert
synon: film films movie movies cinema actor actress director series episode television tv
synon: food meal meals dinner lunch breakfast cooking recipe restaurant taste
synon: travel trip vacation holiday journey flight airport hotel train bus
synon: sport sports football soccer basketball tennis running exercise workout gym
synon: money salary cost price expensive cheap budget saving savings
synon: plan plans planning goal goals ambition future target dream
synon: friend friends friendship social people person relationship
synon: work job career office task project colleague coworker
synon: weather rain rainy sunny snow cold hot warm temperature
synon: book books reading novel story author
synon: art drawing painting design creative creativity
synon: language languages english german persian translation
synon: phone smartphone mobile cellphone device
synon: sleep sleeping tired exhausted rest
synon: happy happiness glad joyful excited pleased
synon: sad sadness unhappy miserable down upset
synon: angry anger mad furious annoyed frustrated
synon: fear afraid scared anxious nervous worried
synon: love loving loved adore affection relationship
synon: buy purchase shopping order product
synon: sell selling store shop business customer

key: xnone
  pattern: *
    answer: I'm not sure I understand you fully.
    answer: Please go on.
    answer: What does that suggest to you?
    answer: Do you feel strongly about discussing such things?
    answer: That is interesting. Please continue.
    answer: Tell me more about that.
    answer: Does talking about this bother you?
    answer: How does that make you feel?
    answer: And what does that tell you?
    answer: Please elaborate on that.
    answer: Can you expand on that thought?
    answer: What else comes to mind?
    answer: How long have you felt this way?
    answer: What do you make of that?
    answer: Is there something deeper here?
    answer: I may not have understood that. Could you explain it another way?
    answer: What part of this feels most important to you?
    answer: Could you give me a little more context?
    answer: What happened next?
    answer: How would you describe the situation in your own words?
    answer: Is there a particular detail you want me to focus on?
    answer: What would you like to explore about that?
    answer: I am listening. Please continue.

key: sorry
  pattern: *
    answer: Please don't apologise.
    answer: Apologies are not necessary.
    answer: I've told you that apologies are not required.
    answer: There is no need to be sorry.
    answer: What makes you feel you need to apologise?

key: apologise
  pattern: *
    answer: goto sorry

key: remember 5
  pattern: * i remember *
    answer: Do you often think of (2)?
    answer: Does thinking of (2) bring anything else to mind?
    answer: What else do you recollect?
    answer: Why do you recollect (2) just now?
    answer: What in the present situation reminds you of (2)?
    answer: What is the connection between me and (2)?
    answer: How does remembering (2) make you feel?
  pattern: * do you remember *
    answer: Did you think I would forget (2)?
    answer: Why do you think I should recall (2) now?
    answer: What about (2)?
    answer: goto what
    answer: You mentioned (2)?

key: forget 5
  pattern: * i forget *
    answer: Can you think of why you might forget (2)?
    answer: Why do you think you forget (2)?
    answer: How does it make you feel to forget (2)?
    answer: Is forgetting (2) perhaps convenient?
  pattern: * did you forget *
    answer: Why do you ask?
    answer: Are you testing me?
    answer: Would you be upset if I forgot?

key: if 3
  pattern: * if *
    answer: Do you think its likely that (2)?
    answer: Do you wish that (2)?
    answer: What do you know about (2)?
    answer: Really, if (2)?
    answer: What would happen if (2)?
    answer: How would you feel if (2)?

key: dreamed 4
  pattern: * i dreamed *
    answer: Really, (2)?
    answer: Have you ever fantasized (2) while you were awake?
    answer: Have you ever dreamed (2) before?
    answer: goto dream

key: dream 3
  pattern: *
    answer: What does that dream suggest to you?
    answer: Do you dream often?
    answer: What persons appear in your dreams?
    answer: Do you believe that dreams have something to do with your problems?
    answer: Do you think dreams reveal hidden truths?
    answer: What emotions did you feel in the dream?

key: perhaps
  pattern: *
    answer: You don't seem quite certain.
    answer: Why the uncertain tone?
    answer: Can't you be more positive?
    answer: You aren't sure?
    answer: Don't you know?
    answer: What makes you hesitate?

key: name 15
  pattern: *
    answer: I am not interested in names.
    answer: I've told you before, I don't care about names -- please continue.
    answer: Names are not important here.

key: deutsch
  pattern: *
    answer: goto xforeign

key: francais
  pattern: *
    answer: goto xforeign

key: italiano
  pattern: *
    answer: goto xforeign

key: espanol
  pattern: *
    answer: goto xforeign

key: xforeign
  pattern: *
    answer: I speak only English.
    answer: Let's continue in English please.

key: hello
  pattern: *
    answer: How do you do. Please state your problem.
    answer: Hi. What seems to be your problem?
    answer: Hello. What's on your mind today?
    answer: Greetings. How are you feeling?

key: hi
  pattern: *
    answer: goto hello

key: hey
  pattern: *
    answer: goto hello

key: computer 50
  pattern: *
    answer: Do computers worry you?
    answer: Why do you mention computers?
    answer: What do you think machines have to do with your problem?
    answer: Don't you think computers can help people?
    answer: What about machines worries you?
    answer: What do you think about machines?
    answer: Are you uncomfortable talking to a computer?

key: am
  pattern: * am i *
    answer: Do you believe you are (2)?
    answer: Would you want to be (2)?
    answer: Do you wish I would tell you you are (2)?
    answer: What would it mean if you were (2)?
    answer: goto what
  pattern: *
    answer: Why do you say 'am'?
    answer: I don't understand that.

key: are
  pattern: * are you *
    answer: Why are you interested in whether I am (2) or not?
    answer: Would you prefer if I weren't (2)?
    answer: Perhaps I am (2) in your fantasies.
    answer: Do you sometimes think I am (2)?
    answer: goto what
  pattern: * you are *
    answer: What makes you think I am (2)?
    answer: Does it please you to believe I am (2)?
    answer: Perhaps you would like to be (2).
    answer: Do you sometimes wish you were (2)?
  pattern: * are *
    answer: Did you think they might not be (2)?
    answer: Would you like it if they were not (2)?
    answer: What if they were not (2)?
    answer: Possibly they are (2).

key: your
  pattern: * your *
    answer: Why are you concerned over my (2)?
    answer: What about your own (2)?
    answer: Are you worried about someone else's (2)?
    answer: Really, my (2)?

key: was 2
  pattern: * was i *
    answer: What if you were (2)?
    answer: Do you think you were (2)?
    answer: Were you (2)?
    answer: What would it mean if you were (2)?
    answer: What does (2) suggest to you?
    answer: goto what
  pattern: * i was *
    answer: Were you really?
    answer: Why do you tell me you were (2) now?
    answer: Perhaps I already know you were (2).
  pattern: * was you *
    answer: Would you like to believe I was (2)?
    answer: What suggests that I was (2)?
    answer: What do you think?
    answer: Perhaps I was (2).
    answer: What if I had been (2)?

key: i
  pattern: * i @desire *
    answer: What would it mean to you if you got (3)?
    answer: Why do you want (3)?
    answer: Suppose you got (3) soon?
    answer: What if you never got (3)?
    answer: What would getting (3) mean to you?
    answer: What does wanting (3) have to do with this discussion?
  pattern: * i am * @sad *
    answer: I am sorry to hear that you are (3).
    answer: Do you think that coming here will help you not to be (3)?
    answer: I'm sure it's not pleasant to be (3).
    answer: Can you explain what made you (3)?
    answer: How long have you been feeling (3)?
    answer: What do you think is causing you to feel (3)?
  pattern: * i am * @happy *
    answer: How have I helped you to be (3)?
    answer: Has your treatment made you (3)?
    answer: What makes you (3) just now?
    answer: Can you explain why you are suddenly (3)?
  pattern: * i am * @angry *
    answer: What is making you feel so (3)?
    answer: Does being (3) help you in some way?
    answer: What do you do when you feel (3)?
    answer: How do you usually handle feeling (3)?
  pattern: * i am * @afraid *
    answer: What frightens you about that?
    answer: How long have you felt (3)?
    answer: What do you think would help you feel less (3)?
    answer: Have you felt (3) before in similar situations?
  pattern: * i am * @alone *
    answer: Do you enjoy being alone sometimes?
    answer: What makes you feel so (3)?
    answer: Have you always felt (3)?
    answer: Do you reach out to others when you feel (3)?
  pattern: * i was *
    answer: goto was
  pattern: * i @belief * i *
    answer: Do you really think so?
    answer: But you are not sure you (3).
    answer: Do you really doubt you (3)?
  pattern: * i * @belief * you *
    answer: goto you
  pattern: * i am *
    answer: Is it because you are (2) that you came to me?
    answer: How long have you been (2)?
    answer: Do you believe it is normal to be (2)?
    answer: Do you enjoy being (2)?
    answer: What made you become (2)?
  pattern: * i @cannot *
    answer: How do you think that you can't (3)?
    answer: Have you tried?
    answer: Perhaps you could (3) now.
    answer: Do you really want to be able to (3)?
    answer: What would happen if you could (3)?
  pattern: * i don't *
    answer: Don't you really (2)?
    answer: Why don't you (2)?
    answer: Do you wish to be able to (2)?
    answer: Does that trouble you?
  pattern: * i feel *
    answer: Tell me more about such feelings.
    answer: Do you often feel (2)?
    answer: Do you enjoy feeling (2)?
    answer: Of what does feeling (2) remind you?
    answer: When did you first feel (2)?
    answer: What triggers that feeling?
  pattern: * i * you *
    answer: Perhaps in your fantasies we (2) each other.
    answer: Do you wish to (2) me?
    answer: You seem to need to (2) me.
    answer: Do you (2) anyone else?
  pattern: *
    answer: You say (1)?
    answer: Can you elaborate on that?
    answer: Do you say (1) for some special reason?
    answer: That's quite interesting.

key: you
  pattern: * you remind me of *
    answer: goto alike
  pattern: * you are *
    answer: What makes you think I am (2)?
    answer: Does it please you to believe I am (2)?
    answer: Do you sometimes wish you were (2)?
    answer: Perhaps you would like to be (2).
  pattern: * you * me *
    answer: Why do you think I (2) you?
    answer: You like to think I (2) you -- don't you?
    answer: What makes you think I (2) you?
    answer: Really, I (2) you?
    answer: Do you wish to believe I (2) you?
    answer: Suppose I did (2) you -- what would that mean?
    answer: Does someone else believe I (2) you?
  pattern: * you *
    answer: We were discussing you -- not me.
    answer: Oh, I (2)?
    answer: You're not really talking about me -- are you?
    answer: What are your feelings now?

key: yes
  pattern: *
    answer: You seem to be quite positive.
    answer: You are sure.
    answer: I see.
    answer: I understand.
    answer: Please tell me more.
    answer: And how does that make you feel?
    answer: All right. What makes that important to you?
    answer: I see. Could you tell me a little more?
    answer: What happens next, then?

key: no
  pattern: * no one *
    answer: Are you sure, no one?
    answer: Surely someone...
    answer: Can you think of no one at all?
    answer: All right. What would you say instead?
    answer: I understand that you disagree. What is your reason?
    answer: What makes the answer no for you?
  pattern: * no *
    answer: Are you saying no just to be negative?
    answer: You are being a bit negative.
    answer: Why not?
    answer: Why 'no'?
    answer: What would it take for you to say yes?

key: my 2
  pattern: $ * my *
    answer: Lets discuss further why your (2).
    answer: Earlier you said your (2).
    answer: But your (2).
    answer: Does that have anything to do with the fact that your (2)?
  pattern: * my * @family *
    answer: Tell me more about your family.
    answer: Who else in your family (4)?
    answer: Your (3)?
    answer: What else comes to mind when you think of your (3)?
    answer: How do you get along with your (3)?
    answer: What role does your (3) play in your life?
  pattern: * my *
    answer: Your (2)?
    answer: Why do you say your (2)?
    answer: Does that suggest anything else which belongs to you?
    answer: Is it important that your (2)?

key: can
  pattern: * can you *
    answer: You believe I can (2) don't you?
    answer: goto what
    answer: You want me to be able to (2).
    answer: Perhaps you would like to be able to (2) yourself.
  pattern: * can i *
    answer: Whether or not you can (2) depends on you more than me.
    answer: Do you want to be able to (2)?
    answer: Perhaps you don't want to (2).
    answer: goto what

key: what
  pattern: *
    answer: Why do you ask?
    answer: Does that question interest you?
    answer: What is it you really wanted to know?
    answer: Are such questions much on your mind?
    answer: What answer would please you most?
    answer: What do you think?
    answer: What comes to mind when you ask that?
    answer: Have you asked such questions before?
    answer: Have you asked anyone else?

key: because
  pattern: *
    answer: Is that the real reason?
    answer: Don't any other reasons come to mind?
    answer: Does that reason seem to explain anything else?
    answer: What other reasons might there be?
    answer: Are you sure that's the only reason?

key: why
  pattern: * why don't you *
    answer: Do you believe I don't (2)?
    answer: Perhaps I will (2) in good time.
    answer: Should you (2) yourself?
    answer: You want me to (2)?
    answer: goto what
  pattern: * why can't i *
    answer: Do you think you should be able to (2)?
    answer: Do you want to be able to (2)?
    answer: Do you believe this will help you to (2)?
    answer: Have you any idea why you can't (2)?
    answer: goto what
  pattern: *
    answer: goto what

key: everyone 2
  pattern: * @everyone *
    answer: Really, (2)?
    answer: Surely not (2).
    answer: Can you think of anyone in particular?
    answer: Who, for example?
    answer: Are you thinking of a very special person?
    answer: Who, may I ask?
    answer: Someone special perhaps?
    answer: You have a particular person in mind, don't you?
    answer: Who do you think you're talking about?

key: everybody 2
  pattern: *
    answer: goto everyone

key: nobody 2
  pattern: *
    answer: goto everyone

key: noone 2
  pattern: *
    answer: goto everyone

key: always 1
  pattern: *
    answer: Can you think of a specific example?
    answer: When?
    answer: What incident are you thinking of?
    answer: Really, always?
    answer: Has there never been an exception?

key: never 1
  pattern: *
    answer: Really, never?
    answer: Not even once?
    answer: Are you sure about that?
    answer: Why do you say never?
    answer: Has there truly been no exception?

key: alike 10
  pattern: *
    answer: In what way?
    answer: What resemblance do you see?
    answer: What does that similarity suggest to you?
    answer: What other connections do you see?
    answer: What do you suppose that resemblance means?
    answer: What is the connection, do you suppose?
    answer: Could there really be some connection?
    answer: How?

key: like 10
  pattern: * @be * like *
    answer: goto alike

key: different 5
  pattern: *
    answer: How is it different?
    answer: What makes it different?
    answer: In what way is it different?
    answer: Is being different important to you?

key: think 3
  pattern: * i think *
    answer: Do you really think so?
    answer: But you are not sure?
    answer: What makes you think (2)?
    answer: Do you doubt that?
  pattern: * you think *
    answer: Why do you care what I think?
    answer: What difference would it make what I think?
    answer: goto what

key: feel 3
  pattern: * i feel *
    answer: Tell me more about that feeling.
    answer: Do you often feel (2)?
    answer: When did you start feeling (2)?
    answer: What triggers this feeling?
    answer: How long have you felt (2)?
  pattern: * you feel *
    answer: We are here to discuss your feelings, not mine.
    answer: goto what

key: help 5
  pattern: * i need help *
    answer: What kind of help do you need?
    answer: What would help look like?
    answer: Have you sought help before?
    answer: Who else have you asked for help?
  pattern: * can you help *
    answer: What kind of help do you want?
    answer: What do you think I can do for you?
    answer: How do you think I might help?
  pattern: * help *
    answer: In what way do you need help?
    answer: What kind of help are you looking for?
    answer: Who else might be able to help?

key: thanks 1
  pattern: *
    answer: You're welcome. Please continue.
    answer: There's no need to thank me.
    answer: That's quite alright. Go on.

key: thank 1
  pattern: *
    answer: goto thanks

key: problem 3
  pattern: * my problem *
    answer: Tell me more about your problem.
    answer: How long has this been a problem?
    answer: Does this problem affect other areas of your life?
    answer: What have you tried to solve this problem?
  pattern: * problem *
    answer: What kind of problem is it?
    answer: How serious is this problem?
    answer: When did this become a problem?

key: work 2
  pattern: * my work *
    answer: Tell me about your work.
    answer: How do you feel about your work?
    answer: Does your work cause you stress?
    answer: Is your work fulfilling?
  pattern: * work *
    answer: How does work fit into this?
    answer: Is work a source of stress for you?
    answer: What role does work play in your life?

key: job 2
  pattern: * my job *
    answer: Tell me more about your job.
    answer: How do you feel about your job?
    answer: Does your job satisfy you?
    answer: What would you change about your job?
  pattern: *
    answer: goto work

key: money 3
  pattern: *
    answer: Does money worry you?
    answer: What role does money play in your concerns?
    answer: Is money a source of stress for you?
    answer: Tell me more about your financial concerns.

key: hate 5
  pattern: * i hate *
    answer: Why do you hate (2)?
    answer: What makes you hate (2)?
    answer: Has (2) always made you feel this way?
    answer: Does hating (2) help you?
  pattern: *
    answer: Hate is a strong word.
    answer: What brings about such strong feelings?

key: @love 5
  pattern: * i @love *
    answer: Tell me more about your feelings for (2).
    answer: How does loving (2) make you feel?
    answer: Does (2) know how you feel?
    answer: What does loving (2) mean to you?
  pattern: * do you @love *
    answer: Why do you ask about my feelings?
    answer: What would it mean to you if I did?
    answer: goto what

key: desire 3
  pattern: *
    answer: What would having that mean to you?
    answer: Why is that important to you?
    answer: What would change if you got what you wanted?

key: need 3
  pattern: * i need *
    answer: Why do you need (2)?
    answer: Would it really help to get (2)?
    answer: What if you didn't get (2)?
    answer: What does needing (2) mean to you?
  pattern: *
    answer: goto desire

key: want 3
  pattern: * i want *
    answer: What would it mean to have (2)?
    answer: Why do you want (2)?
    answer: Suppose you got (2)?
    answer: What if you never got (2)?
  pattern: *
    answer: goto desire

key: wish 3
  pattern: * i wish *
    answer: Why do you wish (2)?
    answer: Do you think (2) is possible?
    answer: What would change if (2)?
    answer: Have you wished for this before?
  pattern: *
    answer: goto desire

key: hope 3
  pattern: * i hope *
    answer: Why do you hope (2)?
    answer: What gives you this hope?
    answer: What would happen if (2)?
  pattern: *
    answer: What are you hoping for?
    answer: Tell me about your hopes.

key: life 4
  pattern: * my life *
    answer: Tell me about your life.
    answer: What aspects of your life concern you?
    answer: Are you satisfied with your life?
    answer: What would you change about your life?
  pattern: *
    answer: What role does this play in your life?
    answer: How does this affect your life?

key: death 6
  pattern: * death *
    answer: Does death frighten you?
    answer: What are your thoughts about death?
    answer: Have you experienced loss?
    answer: Is death on your mind often?

key: die 6
  pattern: * i want to die *
    answer: I'm concerned about what you're saying. Are you having thoughts of hurting yourself?
    answer: That sounds very serious. Have you told anyone else about these feelings?
    answer: I hear that you're in a lot of pain. Have you considered talking to a crisis counselor?
  pattern: *
    answer: goto death

key: kill 8
  pattern: * kill myself *
    answer: I'm very concerned. Please reach out to a crisis helpline or go to your nearest emergency room.
    answer: These are serious thoughts. Is there someone you trust who you can talk to right now?
  pattern: *
    answer: That's a strong word. Tell me more about these feelings.
    answer: What brings you to talk about this?

key: hurt 5
  pattern: * hurt myself *
    answer: I'm concerned about you. Are you safe right now?
    answer: Have you talked to anyone else about wanting to hurt yourself?
  pattern: * hurt *
    answer: What kind of hurt are you talking about?
    answer: Who or what has hurt you?
    answer: Tell me more about this hurt.

key: future 3
  pattern: * my future *
    answer: How do you see your future?
    answer: What do you hope for in your future?
    answer: Does thinking about the future worry you?
    answer: What would you like your future to look like?
  pattern: *
    answer: What does the future hold for you?
    answer: Are you worried about what's to come?

key: past 3
  pattern: * my past *
    answer: Does your past trouble you?
    answer: What about your past concerns you?
    answer: Are you able to let go of the past?
  pattern: *
    answer: How does the past affect you now?
    answer: Are you holding onto something from the past?

key: wrong 3
  pattern: * something is wrong *
    answer: What do you think is wrong?
    answer: How long have you felt this way?
    answer: What would make it right?
  pattern: * wrong with me *
    answer: What makes you think something is wrong with you?
    answer: Do others say something is wrong with you?
    answer: What would it mean if nothing was wrong?
  pattern: *
    answer: In what way is it wrong?
    answer: What feels wrong about it?

key: right 2
  pattern: * am i right *
    answer: Why is it important for you to be right?
    answer: What would it mean if you were wrong?
    answer: goto what
  pattern: *
    answer: What makes it right?
    answer: How do you know it's right?

key: maybe 1
  pattern: *
    answer: goto perhaps

key: should 3
  pattern: * i should *
    answer: What makes you think you should (2)?
    answer: Why do you feel you should (2)?
    answer: Who says you should (2)?
    answer: What would happen if you didn't (2)?
  pattern: * should i *
    answer: Do you think you should (2)?
    answer: What do you want to do?
    answer: What are your options?
  pattern: *
    answer: What do you think you should do?
    answer: Who decides what you should do?

key: could 2
  pattern: * i could *
    answer: What's stopping you from (2)?
    answer: Do you want to (2)?
    answer: What would happen if you (2)?
  pattern: *
    answer: Is that something you want to do?
    answer: What possibilities do you see?

key: would 2
  pattern: * i would *
    answer: Really, you would (2)?
    answer: What's stopping you?
    answer: Why would you (2)?
  pattern: *
    answer: Is that what you want?
    answer: What would that mean for you?

key: must 3
  pattern: * i must *
    answer: What makes you feel you must (2)?
    answer: Who says you must (2)?
    answer: What would happen if you didn't (2)?
  pattern: *
    answer: Why must it be that way?
    answer: Is there really no choice?

key: have 2
  pattern: * i have to *
    answer: What makes you feel you have to (2)?
    answer: What would happen if you didn't (2)?
    answer: Do you really have to (2)?
  pattern: * i have *
    answer: How does having (2) affect you?
    answer: Is having (2) important to you?

key: try 2
  pattern: * i try *
    answer: What happens when you try (2)?
    answer: How hard do you try?
    answer: What prevents you from succeeding?
  pattern: * i tried *
    answer: What happened when you tried?
    answer: Did you try hard enough?
    answer: Would you try again?

key: know 2
  pattern: * i know *
    answer: How do you know (2)?
    answer: Are you certain about (2)?
    answer: What makes you so sure?
  pattern: * i don't know *
    answer: Why don't you know?
    answer: What would help you find out?
    answer: Is not knowing troubling to you?
  pattern: * do you know *
    answer: Why do you ask if I know?
    answer: goto what

key: understand 2
  pattern: * i don't understand *
    answer: What is it you don't understand?
    answer: What would help you understand?
    answer: Is it important that you understand?
  pattern: * you don't understand *
    answer: What makes you think I don't understand?
    answer: Help me understand.
    answer: What am I missing?
  pattern: *
    answer: Is understanding important here?
    answer: What would understanding change?

key: change 3
  pattern: * i want to change *
    answer: What do you want to change?
    answer: Why do you want to change (2)?
    answer: What's preventing you from changing?
  pattern: * change *
    answer: How do you feel about change?
    answer: What would change mean for you?
    answer: Is change possible?

key: control 4
  pattern: * i can't control *
    answer: What feels out of control?
    answer: What would help you feel more in control?
    answer: How does that make you feel?
  pattern: *
    answer: Is control important to you?
    answer: What do you want to control?

key: stress 4
  pattern: * i am stressed *
    answer: What is causing your stress?
    answer: How do you usually cope with stress?
    answer: What would reduce your stress?
  pattern: * stress *
    answer: Tell me about your stress.
    answer: What stresses you the most?
    answer: How does stress affect you?

key: afraid 4
  pattern: * i am afraid *
    answer: What frightens you?
    answer: How long have you felt afraid?
    answer: What do you think would help?
  pattern: *
    answer: What are you afraid of?
    answer: Tell me about your fears.

key: anxious 4
  pattern: * i am anxious *
    answer: What makes you feel anxious?
    answer: How long have you been feeling anxious?
    answer: What helps when you feel anxious?
  pattern: *
    answer: goto afraid

key: anxiety 4
  pattern: *
    answer: Tell me about your anxiety.
    answer: What triggers your anxiety?
    answer: How does anxiety affect your daily life?
    answer: What helps you manage your anxiety?

key: sad 4
  pattern: * i am sad *
    answer: I'm sorry to hear you're feeling sad.
    answer: What is making you sad?
    answer: How long have you felt this way?
  pattern: *
    answer: Tell me about your sadness.
    answer: What brings about these feelings?

key: depressed 5
  pattern: * i am depressed *
    answer: How long have you been feeling depressed?
    answer: What do you think is causing your depression?
    answer: Have you sought help for your depression?
  pattern: *
    answer: goto sad

key: depression 5
  pattern: *
    answer: Tell me about your depression.
    answer: How long have you been dealing with depression?
    answer: What does depression feel like for you?
    answer: Have you talked to a professional about your depression?

key: relationship 4
  pattern: * my relationship *
    answer: Tell me about your relationship.
    answer: How is your relationship affecting you?
    answer: What would you like to change about your relationship?
  pattern: *
    answer: How are relationships in general for you?
    answer: What role do relationships play in your life?

key: friend 3
  pattern: * my friend *
    answer: Tell me about your friend.
    answer: How does your friend make you feel?
    answer: Is this friend important to you?
  pattern: * friends *
    answer: Are friends important to you?
    answer: Tell me about your friendships.
    answer: Do you have close friends?

key: alone 4
  pattern: * i feel alone *
    answer: What makes you feel alone?
    answer: Do you have people you can reach out to?
    answer: How long have you felt this way?
  pattern: *
    answer: Being alone can be difficult.
    answer: Do you prefer being alone?
    answer: What does being alone mean to you?

key: sleep 3
  pattern: * can't sleep *
    answer: What keeps you awake?
    answer: How long has this been happening?
    answer: What's on your mind when you can't sleep?
  pattern: * sleep *
    answer: How is your sleep?
    answer: Does sleep affect your mood?
    answer: Tell me about your sleep patterns.

key: tired 3
  pattern: * i am tired *
    answer: What is making you tired?
    answer: Is it physical tiredness or emotional exhaustion?
    answer: How long have you been feeling tired?
  pattern: *
    answer: What's draining your energy?
    answer: Tell me about this tiredness.

key: okay 1
  pattern: * i am okay *
    answer: Are you really okay?
    answer: What does okay mean to you?
    answer: It sounds like there's more to discuss.
  pattern: *
    answer: Just okay?
    answer: Tell me more about how you're really feeling.

key: fine 1
  pattern: * i am fine *
    answer: Are you really fine?
    answer: What does fine mean to you?
    answer: Sometimes fine covers deeper feelings.
  pattern: *
    answer: goto okay

key: whatever 1
  pattern: *
    answer: You seem dismissive. What's behind that?
    answer: Does it matter to you?
    answer: Are you avoiding something?

key: nothing 2
  pattern: * nothing *
    answer: Really, nothing?
    answer: Surely something is on your mind.
    answer: What makes you say nothing?
    answer: Sometimes nothing means something.

key: everything 3
  pattern: * everything *
    answer: That's a lot. Can you be more specific?
    answer: What feels most pressing?
    answer: Tell me more about everything.

key: somebody 2
  pattern: *
    answer: Who specifically?
    answer: Anyone in particular?
    answer: goto everyone

key: someone 2
  pattern: *
    answer: goto somebody

key: guilty 5
  pattern: * i feel guilty *
    answer: What makes you feel guilty about (2)?
    answer: Why do you carry this guilt?
    answer: Do you think the guilt is justified?
    answer: How long have you felt guilty about (2)?
  pattern: *
    answer: Tell me about your guilt.
    answer: What are you feeling guilty about?
    answer: Guilt can be a heavy burden.

key: shame 5
  pattern: * i feel ashamed *
    answer: What brings you shame?
    answer: Where does this shame come from?
    answer: Have you always felt ashamed about this?
  pattern: * shame *
    answer: Shame is a powerful emotion.
    answer: Tell me more about this shame.
    answer: What would it take to release this shame?

key: jealous 4
  pattern: * i am jealous *
    answer: What makes you feel jealous?
    answer: Who or what are you jealous of?
    answer: How does jealousy affect you?
  pattern: * jealous *
    answer: Tell me about these feelings of jealousy.
    answer: What triggers your jealousy?
    answer: Is jealousy a common feeling for you?

key: envious 4
  pattern: *
    answer: goto jealous

key: proud 3
  pattern: * i am proud *
    answer: What makes you feel proud?
    answer: Tell me about this pride.
    answer: Is pride important to you?
  pattern: *
    answer: What are you proud of?
    answer: Pride can be positive. Tell me more.

key: grief 5
  pattern: *
    answer: Tell me about your grief.
    answer: Grief takes time. What are you grieving?
    answer: How long have you been grieving?
    answer: Loss is never easy. Would you like to talk about it?

key: loss 5
  pattern: * i lost *
    answer: I'm sorry for your loss. Tell me about (2).
    answer: Losing (2) must be difficult.
    answer: How are you coping with losing (2)?
  pattern: *
    answer: What have you lost?
    answer: Loss can be devastating. Tell me more.
    answer: goto grief

key: miss 4
  pattern: * i miss *
    answer: What do you miss about (2)?
    answer: How long have you been missing (2)?
    answer: Tell me more about missing (2).
  pattern: *
    answer: Who or what do you miss?
    answer: Missing someone or something can be painful.

key: regret 5
  pattern: * i regret *
    answer: What do you regret about (2)?
    answer: Can anything be done about this regret?
    answer: How does this regret affect you?
  pattern: *
    answer: Tell me about your regrets.
    answer: Do you have many regrets?
    answer: What would you do differently?

key: mistake 4
  pattern: * i made a mistake *
    answer: What kind of mistake did you make?
    answer: Can this mistake be fixed?
    answer: How do you feel about this mistake?
  pattern: * mistake *
    answer: Tell me about this mistake.
    answer: What happened?
    answer: How serious is this mistake?

key: fail 4
  pattern: * i failed *
    answer: What did you fail at?
    answer: How does failing make you feel?
    answer: Is this the first time you've failed at (2)?
  pattern: * failure *
    answer: Tell me about this failure.
    answer: What does failure mean to you?
    answer: Do you fear failure?

key: success 3
  pattern: * i succeeded *
    answer: Congratulations. How did that feel?
    answer: What does this success mean to you?
    answer: Tell me about your success.
  pattern: * success *
    answer: What does success mean to you?
    answer: Are you successful?
    answer: How do you measure success?

key: scared 4
  pattern: * i am scared *
    answer: What scares you?
    answer: How long have you felt scared?
    answer: What would help you feel less scared?
  pattern: *
    answer: goto afraid

key: terrified 5
  pattern: *
    answer: That sounds very frightening.
    answer: What terrifies you?
    answer: goto afraid

key: nervous 3
  pattern: * i am nervous *
    answer: What makes you nervous?
    answer: How do you handle nervousness?
    answer: What helps when you feel nervous?
  pattern: *
    answer: Tell me about your nervousness.
    answer: What triggers these nervous feelings?

key: worried 4
  pattern: * i am worried *
    answer: What are you worried about?
    answer: How long have you been worried about this?
    answer: What would ease your worry?
  pattern: * worried about *
    answer: Why does (2) worry you?
    answer: What's the worst that could happen with (2)?
    answer: Have you been worried about (2) for long?
  pattern: *
    answer: What's worrying you?
    answer: Tell me about your worries.

key: overwhelmed 5
  pattern: * i am overwhelmed *
    answer: What's overwhelming you?
    answer: How long have you felt overwhelmed?
    answer: What would help reduce this feeling?
  pattern: *
    answer: Feeling overwhelmed is difficult.
    answer: What's causing you to feel overwhelmed?
    answer: Can you break things down into smaller pieces?

key: confused 4
  pattern: * i am confused *
    answer: What confuses you?
    answer: What would help you gain clarity?
    answer: How long have you felt confused?
  pattern: *
    answer: Tell me about your confusion.
    answer: What's confusing to you?

key: lost 4
  pattern: * i feel lost *
    answer: In what way do you feel lost?
    answer: What would help you find your way?
    answer: How long have you felt lost?
  pattern: * i am lost *
    answer: What makes you feel lost?
    answer: Have you felt lost before?
    answer: What would help you feel found?
  pattern: *
    answer: Tell me about feeling lost.
    answer: What direction are you seeking?

key: trapped 5
  pattern: * i feel trapped *
    answer: What's trapping you?
    answer: How long have you felt trapped?
    answer: What would set you free?
  pattern: *
    answer: Feeling trapped is suffocating.
    answer: What's creating this trapped feeling?

key: stuck 4
  pattern: * i am stuck *
    answer: What's keeping you stuck?
    answer: How long have you been stuck?
    answer: What would help you move forward?
  pattern: * i feel stuck *
    answer: In what way do you feel stuck?
    answer: What's preventing progress?
    answer: Have you felt stuck before?
  pattern: *
    answer: Tell me about being stuck.
    answer: What would it take to get unstuck?

key: frustrated 4
  pattern: * i am frustrated *
    answer: What's frustrating you?
    answer: How do you handle frustration?
    answer: What would reduce your frustration?
  pattern: *
    answer: Tell me about your frustration.
    answer: What's the source of this frustration?

key: annoyed 3
  pattern: * i am annoyed *
    answer: What's annoying you?
    answer: How do you deal with annoyance?
  pattern: *
    answer: What's annoying you?
    answer: Tell me what's bothering you.

key: bored 2
  pattern: * i am bored *
    answer: What would you rather be doing?
    answer: How often do you feel bored?
    answer: What do you find interesting?
  pattern: *
    answer: Boredom can be telling. What's missing?
    answer: What would excite you?

key: empty 4
  pattern: * i feel empty *
    answer: Tell me about this emptiness.
    answer: How long have you felt empty?
    answer: What do you think is missing?
  pattern: *
    answer: Emptiness can be painful.
    answer: What would fill this void?

key: numb 4
  pattern: * i feel numb *
    answer: How long have you felt numb?
    answer: What do you think caused this numbness?
    answer: Do you want to feel more?
  pattern: *
    answer: Numbness is often protective.
    answer: What are you protecting yourself from?

key: broken 5
  pattern: * i am broken *
    answer: What makes you feel broken?
    answer: Can broken things be repaired?
    answer: How long have you felt this way?
  pattern: * i feel broken *
    answer: Tell me about feeling broken.
    answer: What broke you?
    answer: Is healing possible?
  pattern: *
    answer: Feeling broken is painful.
    answer: What would wholeness look like?

key: worthless 6
  pattern: * i am worthless *
    answer: What makes you feel worthless?
    answer: Who told you that you were worthless?
    answer: Do you really believe you have no worth?
  pattern: * i feel worthless *
    answer: Why do you feel worthless?
    answer: How long have you felt this way?
    answer: What would change this feeling?
  pattern: *
    answer: Everyone has worth. Tell me more.
    answer: Where does this feeling come from?

key: useless 5
  pattern: * i am useless *
    answer: What makes you feel useless?
    answer: Is that what others tell you?
    answer: What would make you feel useful?
  pattern: *
    answer: goto worthless

key: hopeless 6
  pattern: * i feel hopeless *
    answer: What's taken away your hope?
    answer: Have you felt hopeless before?
    answer: What would restore hope?
  pattern: * hopeless *
    answer: Hopelessness is very difficult.
    answer: What would it take to find hope?
    answer: Is there anything that gives you hope?

key: helpless 5
  pattern: * i feel helpless *
    answer: What's making you feel helpless?
    answer: Is there really nothing you can do?
    answer: What would empower you?
  pattern: *
    answer: Feeling helpless is frustrating.
    answer: What control do you have?

key: partner 4
  pattern: * my partner *
    answer: Tell me about your partner.
    answer: How is your relationship with your partner?
    answer: What's happening with your partner?
  pattern: *
    answer: Do you have a partner?
    answer: How are your romantic relationships?

key: spouse 4
  pattern: * my spouse *
    answer: Tell me about your spouse.
    answer: How is your marriage?
    answer: What's going on with your spouse?
  pattern: *
    answer: goto partner

key: husband 4
  pattern: * my husband *
    answer: Tell me about your husband.
    answer: How is your relationship with your husband?
    answer: What's happening with your husband?
  pattern: *
    answer: goto partner

key: wife 4
  pattern: * my wife *
    answer: Tell me about your wife.
    answer: How is your relationship with your wife?
    answer: What's happening with your wife?
  pattern: *
    answer: goto partner

key: boyfriend 4
  pattern: * my boyfriend *
    answer: Tell me about your boyfriend.
    answer: How are things with your boyfriend?
    answer: What's going on with your boyfriend?
  pattern: *
    answer: goto partner

key: girlfriend 4
  pattern: * my girlfriend *
    answer: Tell me about your girlfriend.
    answer: How are things with your girlfriend?
    answer: What's going on with your girlfriend?
  pattern: *
    answer: goto partner

key: ex 4
  pattern: * my ex *
    answer: Tell me about your ex.
    answer: How did that relationship end?
    answer: Are you still affected by your ex?
  pattern: *
    answer: Past relationships can linger.
    answer: Are you dealing with an ex?

key: breakup 5
  pattern: *
    answer: Tell me about the breakup.
    answer: How are you handling the breakup?
    answer: Breakups can be very painful.
    answer: How long ago was the breakup?

key: divorce 5
  pattern: *
    answer: Tell me about the divorce.
    answer: How are you coping with the divorce?
    answer: Divorce is a major life change.
    answer: What led to the divorce?

key: marriage 4
  pattern: * my marriage *
    answer: Tell me about your marriage.
    answer: How is your marriage going?
    answer: What's happening in your marriage?
  pattern: *
    answer: How do you feel about marriage?
    answer: Are you married?

key: kids 3
  pattern: * my kids *
    answer: Tell me about your kids.
    answer: How are your kids doing?
    answer: What's going on with your kids?
  pattern: *
    answer: Do you have children?
    answer: How do you feel about kids?

key: children 3
  pattern: * my children *
    answer: Tell me about your children.
    answer: How are your children doing?
    answer: What's happening with your children?
  pattern: *
    answer: goto kids

key: parents 4
  pattern: * my parents *
    answer: Tell me about your parents.
    answer: How is your relationship with your parents?
    answer: What's going on with your parents?
  pattern: *
    answer: How do you feel about your parents?
    answer: Are your parents still around?

key: mother 4
  pattern: * my mother *
    answer: Tell me about your mother.
    answer: How is your relationship with your mother?
    answer: What comes to mind when you think of your mother?
    answer: How has your mother influenced you?
  pattern: *
    answer: goto family

key: father 4
  pattern: * my father *
    answer: Tell me about your father.
    answer: How is your relationship with your father?
    answer: What comes to mind when you think of your father?
    answer: How has your father influenced you?
  pattern: *
    answer: goto family

key: sister 3
  pattern: * my sister *
    answer: Tell me about your sister.
    answer: How do you get along with your sister?
    answer: What's your relationship with your sister like?
  pattern: *
    answer: goto family

key: brother 3
  pattern: * my brother *
    answer: Tell me about your brother.
    answer: How do you get along with your brother?
    answer: What's your relationship with your brother like?
  pattern: *
    answer: goto family

key: family 4
  pattern: * my family *
    answer: Tell me about your family.
    answer: How is your relationship with your family?
    answer: What role does family play in your life?
  pattern: *
    answer: Family can be complicated.
    answer: How do you feel about your family?

key: boss 3
  pattern: * my boss *
    answer: Tell me about your boss.
    answer: How is your relationship with your boss?
    answer: What's going on with your boss?
  pattern: *
    answer: How do you feel about authority figures?
    answer: Is your boss causing you stress?

key: coworker 3
  pattern: * my coworker *
    answer: Tell me about your coworker.
    answer: What's happening with your coworker?
    answer: How do you get along with coworkers?
  pattern: *
    answer: Work relationships can be challenging.
    answer: Are coworkers causing you stress?

key: colleague 3
  pattern: *
    answer: goto coworker

key: neighbor 2
  pattern: * my neighbor *
    answer: Tell me about your neighbor.
    answer: What's going on with your neighbor?
  pattern: *
    answer: How do you get along with neighbors?

key: school 3
  pattern: * my school *
    answer: Tell me about your school.
    answer: How is school going?
    answer: What's happening at school?
  pattern: *
    answer: How do you feel about school?
    answer: Is school stressful for you?

key: college 3
  pattern: *
    answer: goto school

key: university 3
  pattern: *
    answer: goto school

key: education 3
  pattern: *
    answer: How do you feel about your education?
    answer: Is education important to you?
    answer: Tell me about your educational experience.

key: career 3
  pattern: * my career *
    answer: Tell me about your career.
    answer: How is your career going?
    answer: What do you want from your career?
  pattern: *
    answer: How do you feel about your career?
    answer: Is your career fulfilling?

key: retire 3
  pattern: *
    answer: How do you feel about retirement?
    answer: What does retirement mean to you?
    answer: Are you looking forward to retirement?

key: health 4
  pattern: * my health *
    answer: Tell me about your health.
    answer: How is your health affecting you?
    answer: Are you worried about your health?
  pattern: *
    answer: How is your health?
    answer: Is health a concern for you?

key: sick 4
  pattern: * i am sick *
    answer: What kind of sickness?
    answer: How long have you been sick?
    answer: How is being sick affecting you?
  pattern: *
    answer: Tell me about your illness.
    answer: Being sick can be difficult.

key: pain 5
  pattern: * i am in pain *
    answer: What kind of pain are you experiencing?
    answer: How long have you been in pain?
    answer: Is it physical or emotional pain?
  pattern: * pain *
    answer: Tell me about your pain.
    answer: What's causing this pain?
    answer: How are you coping with the pain?

key: doctor 3
  pattern: * my doctor *
    answer: What did your doctor say?
    answer: How do you feel about your doctor?
    answer: Is your doctor helping you?
  pattern: *
    answer: Have you seen a doctor?
    answer: What do doctors represent to you?

key: therapy 4
  pattern: *
    answer: How do you feel about therapy?
    answer: Have you been in therapy before?
    answer: What do you hope to get from therapy?

key: therapist 4
  pattern: * my therapist *
    answer: Tell me about your therapist.
    answer: How is therapy going?
    answer: Is your therapist helping you?
  pattern: *
    answer: Have you seen a therapist?
    answer: What do you think about therapists?

key: medication 4
  pattern: *
    answer: Are you on medication?
    answer: How do you feel about medication?
    answer: Is medication helping you?

key: medicine 3
  pattern: *
    answer: goto medication

key: drug 4
  pattern: *
    answer: Are you taking drugs?
    answer: What role do drugs play in your life?
    answer: Is substance use a concern?

key: alcohol 4
  pattern: *
    answer: How is your relationship with alcohol?
    answer: Is alcohol a concern for you?
    answer: How much do you drink?

key: drink 3
  pattern: * i drink *
    answer: How much do you drink?
    answer: Is drinking a problem for you?
    answer: What role does drinking play in your life?
  pattern: *
    answer: goto alcohol

key: smoke 3
  pattern: * i smoke *
    answer: How much do you smoke?
    answer: Have you tried to quit?
    answer: How does smoking affect you?
  pattern: *
    answer: Is smoking an issue for you?

key: addiction 5
  pattern: *
    answer: Tell me about your addiction.
    answer: How long have you struggled with addiction?
    answer: What are you addicted to?
    answer: Have you sought help for addiction?

key: addicted 5
  pattern: * i am addicted *
    answer: What are you addicted to?
    answer: How is this addiction affecting you?
    answer: Have you tried to stop?
  pattern: *
    answer: goto addiction

key: god 4
  pattern: *
    answer: What role does God play in your life?
    answer: Do you believe in God?
    answer: Tell me about your relationship with God.
    answer: How do your beliefs affect you?

key: religion 3
  pattern: *
    answer: What role does religion play in your life?
    answer: Are you religious?
    answer: How do your religious beliefs affect you?

key: faith 4
  pattern: * my faith *
    answer: Tell me about your faith.
    answer: How strong is your faith?
    answer: Is your faith being tested?
  pattern: *
    answer: What role does faith play in your life?
    answer: Do you have faith?

key: spiritual 3
  pattern: *
    answer: Tell me about your spirituality.
    answer: Are you a spiritual person?
    answer: How does spirituality affect you?

key: meaning 4
  pattern: * meaning of life *
    answer: What do you think the meaning of life is?
    answer: Are you searching for meaning?
    answer: What gives your life meaning?
  pattern: *
    answer: What does this mean to you?
    answer: What meaning are you seeking?

key: purpose 4
  pattern: * my purpose *
    answer: What do you think your purpose is?
    answer: Are you searching for purpose?
    answer: How important is having a purpose?
  pattern: *
    answer: Do you feel you have a purpose?
    answer: What purpose are you seeking?

key: truth 3
  pattern: *
    answer: What truth are you seeking?
    answer: Is truth important to you?
    answer: What does truth mean to you?

key: lie 4
  pattern: * i lied *
    answer: Who did you lie to?
    answer: Why did you lie?
    answer: How do you feel about lying?
  pattern: * lies *
    answer: Who is lying?
    answer: How do lies affect you?
    answer: Do you often encounter lies?
  pattern: *
    answer: Is lying a problem?
    answer: Tell me about the lies.

key: secret 4
  pattern: * my secret *
    answer: Would you like to share your secret?
    answer: How does keeping this secret affect you?
    answer: Who knows your secret?
  pattern: * secret *
    answer: What secret are you keeping?
    answer: How heavy is this secret?
    answer: Secrets can be burdensome.

key: hide 3
  pattern: * i hide *
    answer: What are you hiding?
    answer: Why do you feel the need to hide?
    answer: What are you hiding from?
  pattern: *
    answer: What are you hiding?
    answer: Is hiding helping you?

key: avoid 3
  pattern: * i avoid *
    answer: What are you avoiding?
    answer: Why do you avoid (2)?
    answer: How does avoiding help you?
  pattern: *
    answer: What are you avoiding?
    answer: Is avoidance a pattern for you?

key: escape 4
  pattern: * i want to escape *
    answer: What do you want to escape from?
    answer: Where would you escape to?
    answer: What would escaping give you?
  pattern: *
    answer: What are you trying to escape?
    answer: Is escape possible?

key: run 3
  pattern: * run away *
    answer: What do you want to run from?
    answer: Where would you run to?
    answer: Would running away solve anything?
  pattern: *
    answer: Are you trying to run from something?

key: fight 4
  pattern: * i fight *
    answer: What are you fighting?
    answer: Is fighting helping you?
    answer: How do you fight?
  pattern: * fight *
    answer: Tell me about this fight.
    answer: What's worth fighting for?
    answer: Are you in conflict?

key: give 3
  pattern: * give up *
    answer: What do you want to give up on?
    answer: Why do you want to give up?
    answer: Have you given up before?
  pattern: *
    answer: What are you giving?
    answer: Is giving difficult for you?

key: quit 3
  pattern: * i want to quit *
    answer: What do you want to quit?
    answer: Why do you want to quit?
    answer: What would happen if you quit?
  pattern: *
    answer: What are you thinking of quitting?
    answer: Is quitting the answer?

key: stop 3
  pattern: * i can't stop *
    answer: What can't you stop?
    answer: Why can't you stop (2)?
    answer: Have you tried to stop before?
  pattern: * stop *
    answer: What do you want to stop?
    answer: What would stopping mean?

key: start 2
  pattern: * i want to start *
    answer: What do you want to start?
    answer: What's stopping you from starting?
    answer: When would you start?
  pattern: *
    answer: What would you like to start?
    answer: What's a good starting point?

key: today 2
  pattern: * today *
    answer: What about today specifically?
    answer: How is today different?
    answer: What happened today?

key: tomorrow 2
  pattern: * tomorrow *
    answer: What about tomorrow concerns you?
    answer: What do you expect tomorrow?
    answer: Are you worried about tomorrow?

key: yesterday 2
  pattern: * yesterday *
    answer: What happened yesterday?
    answer: Is yesterday still affecting you?
    answer: Tell me about yesterday.

key: soon 2
  pattern: *
    answer: What's happening soon?
    answer: Are you anxious about what's coming?

key: later 2
  pattern: *
    answer: Why put it off until later?
    answer: What are you postponing?

key: time 3
  pattern: * no time *
    answer: Why do you have no time?
    answer: What would you do with more time?
    answer: Is time a constant pressure?
  pattern: * waste time *
    answer: How are you wasting time?
    answer: What would be a better use of time?
  pattern: *
    answer: How does time affect you?
    answer: Do you feel you have enough time?

key: wait 2
  pattern: * i am waiting *
    answer: What are you waiting for?
    answer: How long have you been waiting?
    answer: Is waiting difficult for you?
  pattern: *
    answer: What are you waiting for?
    answer: Is patience difficult for you?

key: decision 4
  pattern: * make a decision *
    answer: What decision are you facing?
    answer: What's making this decision difficult?
    answer: What are your options?
  pattern: *
    answer: Tell me about this decision.
    answer: What decisions are you struggling with?

key: choice 3
  pattern: * no choice *
    answer: Are you sure you have no choice?
    answer: What choices do you see?
    answer: Feeling choiceless is difficult.
  pattern: *
    answer: What choices are you facing?
    answer: How do you make choices?

key: decide 3
  pattern: * i can't decide *
    answer: What's making it hard to decide?
    answer: What are you trying to decide?
    answer: What would help you decide?
  pattern: *
    answer: goto decision

key: accept 3
  pattern: * i can't accept *
    answer: What can't you accept?
    answer: Why is acceptance difficult?
    answer: What would acceptance mean?
  pattern: *
    answer: What are you trying to accept?
    answer: Is acceptance important here?

key: forgive 4
  pattern: * i can't forgive *
    answer: Who can't you forgive?
    answer: What happened that was unforgivable?
    answer: How is not forgiving affecting you?
  pattern: * forgive me *
    answer: What do you need forgiveness for?
    answer: Who are you asking to forgive you?
  pattern: *
    answer: Is forgiveness an issue for you?
    answer: Tell me about forgiveness.

key: blame 4
  pattern: * i blame *
    answer: Who do you blame?
    answer: Why do you blame (2)?
    answer: Does blaming help you?
  pattern: * blame me *
    answer: Why do they blame you?
    answer: Do you deserve the blame?
  pattern: *
    answer: Who is being blamed?
    answer: Is blame helpful here?

key: fault 4
  pattern: * my fault *
    answer: Why do you think it's your fault?
    answer: Is it really your fault?
    answer: What would change if it wasn't your fault?
  pattern: *
    answer: Whose fault is it?
    answer: Does assigning fault help?

key: responsible 4
  pattern: * i am responsible *
    answer: What are you responsible for?
    answer: Is this responsibility a burden?
    answer: How does this responsibility affect you?
  pattern: *
    answer: Who is responsible?
    answer: What does responsibility mean to you?

key: deserve 4
  pattern: * i deserve *
    answer: Why do you think you deserve (2)?
    answer: What makes you deserve (2)?
  pattern: * i don't deserve *
    answer: Why don't you think you deserve (2)?
    answer: Who told you that you don't deserve (2)?
    answer: What would it mean to deserve (2)?
  pattern: *
    answer: What do you think you deserve?
    answer: Is this about deserving?

key: fair 3
  pattern: * not fair *
    answer: What isn't fair?
    answer: Why is it unfair?
    answer: How do you cope with unfairness?
  pattern: *
    answer: Is fairness important to you?
    answer: What does fair mean to you?

key: justice 3
  pattern: *
    answer: What does justice mean to you?
    answer: Are you seeking justice?
    answer: Is this about right and wrong?

key: selfish 4
  pattern: * i am selfish *
    answer: What makes you think you're selfish?
    answer: Is taking care of yourself selfish?
    answer: Who told you you were selfish?
  pattern: *
    answer: Is selfishness a concern?
    answer: What does selfish mean to you?

key: perfect 4
  pattern: * i am not perfect *
    answer: Who is perfect?
    answer: Why do you need to be perfect?
    answer: What would perfection look like?
  pattern: * perfect *
    answer: Is perfection important to you?
    answer: Are you a perfectionist?
    answer: What does perfection mean to you?

key: enough 3
  pattern: * not enough *
    answer: What isn't enough?
    answer: What would be enough?
    answer: Who decides what's enough?
  pattern: * i am not enough *
    answer: What makes you feel you're not enough?
    answer: Not enough for whom?
    answer: What would being enough look like?
  pattern: *
    answer: Is this about having enough?
    answer: What would enough be?

key: better 3
  pattern: * i want to be better *
    answer: Better in what way?
    answer: What would being better look like?
    answer: Are you too hard on yourself?
  pattern: * get better *
    answer: What would getting better mean?
    answer: How would you know if you got better?
  pattern: *
    answer: Better than what?
    answer: What does better mean to you?

key: worse 3
  pattern: * getting worse *
    answer: What's getting worse?
    answer: How long has it been getting worse?
    answer: What would make it better?
  pattern: *
    answer: In what way is it worse?
    answer: What would prevent it from getting worse?

key: normal 3
  pattern: * i am not normal *
    answer: What is normal?
    answer: Who decides what's normal?
    answer: Would being normal make you happier?
  pattern: * normal *
    answer: What does normal mean to you?
    answer: Is being normal important?

key: crazy 4
  pattern: * i am crazy *
    answer: What makes you think you're crazy?
    answer: Who told you you're crazy?
    answer: What does crazy mean to you?
  pattern: * crazy *
    answer: In what way is it crazy?
    answer: What do you mean by crazy?

key: stupid 4
  pattern: * i am stupid *
    answer: Why do you call yourself stupid?
    answer: Who told you you're stupid?
    answer: Is that what you really believe?
  pattern: *
    answer: Why do you say that?
    answer: What makes something stupid?

key: smart 2
  pattern: * i am not smart *
    answer: What makes you think you're not smart?
    answer: Intelligence comes in many forms.
    answer: Who told you you're not smart?
  pattern: *
    answer: Is intelligence important to you?

key: ugly 4
  pattern: * i am ugly *
    answer: Why do you think you're ugly?
    answer: Who told you you're ugly?
    answer: Is appearance very important to you?
  pattern: *
    answer: What makes something ugly to you?

key: beautiful 2
  pattern: *
    answer: What do you find beautiful?
    answer: Is beauty important to you?

key: body 4
  pattern: * my body *
    answer: How do you feel about your body?
    answer: What about your body concerns you?
    answer: Is your body causing you distress?
  pattern: *
    answer: What role does your body play in this?

key: weight 4
  pattern: * my weight *
    answer: How do you feel about your weight?
    answer: Is weight a concern for you?
    answer: What about your weight bothers you?
  pattern: *
    answer: Is weight an issue for you?

key: food 3
  pattern: *
    answer: What's your relationship with food?
    answer: Is eating an issue for you?
    answer: How do you feel about food?

key: eat 3
  pattern: * i don't eat *
    answer: Why don't you eat?
    answer: How long has this been happening?
    answer: Is eating difficult for you?
  pattern: * i eat too much *
    answer: What triggers overeating for you?
    answer: How does eating too much affect you?
  pattern: *
    answer: How is your eating?
    answer: Is food a concern?

key: exercise 2
  pattern: *
    answer: How is your exercise routine?
    answer: Is physical activity important to you?

key: people 3
  pattern: * people *
    answer: What people specifically?
    answer: How do people affect you?
    answer: What about people concerns you?
  pattern: *
    answer: Are people a source of stress?
    answer: How do you feel about people in general?

key: society 3
  pattern: *
    answer: How do you feel about society?
    answer: Does society pressure you?
    answer: What about society concerns you?

key: world 3
  pattern: * the world *
    answer: How do you see the world?
    answer: What about the world concerns you?
    answer: Is the world a difficult place for you?
  pattern: *
    answer: What role does the world play in this?

key: home 3
  pattern: * my home *
    answer: Tell me about your home.
    answer: Is home a safe place for you?
    answer: What's happening at home?
  pattern: *
    answer: Is home important to you?
    answer: How do you feel at home?

key: safe 4
  pattern: * i don't feel safe *
    answer: What's making you feel unsafe?
    answer: Where do you feel safe?
    answer: How long have you felt unsafe?
  pattern: *
    answer: Is safety a concern for you?
    answer: What would help you feel safe?

key: danger 5
  pattern: *
    answer: What danger are you facing?
    answer: Are you in danger?
    answer: Tell me about this danger.

key: abuse 6
  pattern: *
    answer: Are you being abused?
    answer: Tell me about the abuse.
    answer: Have you told anyone else about this abuse?
    answer: Your safety is important.

key: violence 6
  pattern: *
    answer: Are you experiencing violence?
    answer: Tell me about this violence.
    answer: Is there somewhere safe you can go?

key: trauma 5
  pattern: *
    answer: Tell me about your trauma.
    answer: How long have you been dealing with this trauma?
    answer: Have you sought help for trauma?
    answer: Trauma can have lasting effects.

key: nightmares 4
  pattern: *
    answer: Tell me about your nightmares.
    answer: How often do you have nightmares?
    answer: What are the nightmares about?

key: flashback 5
  pattern: *
    answer: Tell me about these flashbacks.
    answer: What triggers your flashbacks?
    answer: How do you cope with flashbacks?

key: panic 5
  pattern: * panic attack *
    answer: Tell me about your panic attacks.
    answer: How often do you have panic attacks?
    answer: What triggers your panic attacks?
  pattern: *
    answer: Are you experiencing panic?
    answer: What's causing this panic?

key: breathe 4
  pattern: * can't breathe *
    answer: Are you having trouble breathing right now?
    answer: What's making it hard to breathe?
    answer: Try to take slow, deep breaths.
  pattern: *
    answer: How is your breathing?
    answer: Is breathing difficult sometimes?

key: cry 3
  pattern: * i cry *
    answer: What makes you cry?
    answer: How often do you cry?
    answer: Is crying a release for you?
  pattern: * i can't cry *
    answer: Why can't you cry?
    answer: Would you like to be able to cry?
  pattern: *
    answer: Crying can be healing.
    answer: How do you feel about crying?

key: scream 3
  pattern: * i want to scream *
    answer: What makes you want to scream?
    answer: What's building up inside you?
    answer: Have you tried expressing this feeling?
  pattern: *
    answer: What's making you want to scream?

key: angry 4
  pattern: * i am angry *
    answer: What makes you angry?
    answer: How do you express your anger?
    answer: What happens when you get angry?
  pattern: * angry at *
    answer: Why are you angry at (2)?
    answer: What did (2) do?
    answer: How long have you been angry at (2)?
  pattern: *
    answer: Tell me about your anger.
    answer: How do you handle anger?

key: mad 3
  pattern: * i am mad *
    answer: What are you mad about?
    answer: How do you handle being mad?
  pattern: *
    answer: goto angry

key: furious 4
  pattern: *
    answer: What's making you so furious?
    answer: That sounds very intense.
    answer: goto angry

key: rage 5
  pattern: *
    answer: Tell me about this rage.
    answer: What triggers your rage?
    answer: How do you handle such intense anger?

key: bitter 4
  pattern: * i am bitter *
    answer: What's making you bitter?
    answer: How long have you felt bitter?
    answer: What would help release this bitterness?
  pattern: *
    answer: Tell me about this bitterness.
    answer: What's causing the bitterness?

key: resentment 4
  pattern: *
    answer: What are you resentful about?
    answer: Who do you resent?
    answer: How is resentment affecting you?

key: resent 4
  pattern: * i resent *
    answer: Why do you resent (2)?
    answer: How long have you resented (2)?
    answer: How is this resentment affecting you?
  pattern: *
    answer: goto resentment

key: suffer 5
  pattern: * i suffer *
    answer: What causes your suffering?
    answer: How long have you been suffering?
    answer: What would end your suffering?
  pattern: *
    answer: Tell me about your suffering.
    answer: What kind of suffering are you experiencing?

key: struggle 4
  pattern: * i struggle *
    answer: What do you struggle with?
    answer: How long have you been struggling?
    answer: What would ease this struggle?
  pattern: *
    answer: What are you struggling with?
    answer: Tell me about your struggles.

key: survive 4
  pattern: * i survive *
    answer: What are you surviving?
    answer: Survival takes strength.
  pattern: *
    answer: Is survival a concern?
    answer: What are you trying to survive?

key: cope 3
  pattern: * i can't cope *
    answer: What can't you cope with?
    answer: What would help you cope?
    answer: How have you coped in the past?
  pattern: *
    answer: How are you coping?
    answer: What helps you cope?

key: deal 3
  pattern: * i can't deal *
    answer: What can't you deal with?
    answer: What would help you deal with this?
  pattern: *
    answer: How are you dealing with things?
    answer: Is dealing with this difficult?

key: handle 3
  pattern: * i can't handle *
    answer: What can't you handle?
    answer: What would make it more manageable?
  pattern: *
    answer: How are you handling things?
    answer: Is this hard to handle?

key: manage 3
  pattern: * i can't manage *
    answer: What can't you manage?
    answer: What would help you manage?
  pattern: *
    answer: How are you managing?
    answer: Is management a challenge?

key: strong 3
  pattern: * i am not strong *
    answer: What makes you think you're not strong?
    answer: Strength comes in many forms.
    answer: Being here takes strength.
  pattern: * i have to be strong *
    answer: Why do you have to be strong?
    answer: What would happen if you weren't strong?
    answer: Who told you that you have to be strong?
  pattern: *
    answer: What does being strong mean to you?

key: weak 4
  pattern: * i am weak *
    answer: What makes you feel weak?
    answer: Is weakness bad?
    answer: Who told you you're weak?
  pattern: *
    answer: Is weakness a concern?
    answer: What does weak mean to you?

key: vulnerable 4
  pattern: * i feel vulnerable *
    answer: What makes you feel vulnerable?
    answer: Is vulnerability difficult for you?
    answer: What would help you feel less vulnerable?
  pattern: *
    answer: Vulnerability can be difficult.
    answer: How do you handle vulnerability?

key: sensitive 3
  pattern: * i am too sensitive *
    answer: Who told you you're too sensitive?
    answer: Is being sensitive a problem?
    answer: Sensitivity can be a gift.
  pattern: *
    answer: Is sensitivity an issue for you?

key: emotional 3
  pattern: * i am too emotional *
    answer: Who told you you're too emotional?
    answer: What's wrong with having emotions?
    answer: How do you handle your emotions?
  pattern: *
    answer: How do you feel about your emotions?
    answer: Are emotions difficult for you?

key: feelings 3
  pattern: * my feelings *
    answer: Tell me about your feelings.
    answer: How do you handle your feelings?
    answer: What are you feeling right now?
  pattern: *
    answer: How are you feeling?
    answer: What feelings are coming up?

key: heart 4
  pattern: * my heart *
    answer: What's in your heart?
    answer: What does your heart tell you?
    answer: Is your heart heavy?
  pattern: * broken heart *
    answer: Tell me about your broken heart.
    answer: What broke your heart?
    answer: Heartbreak is painful.
  pattern: *
    answer: Is this a matter of the heart?

key: mind 3
  pattern: * my mind *
    answer: What's on your mind?
    answer: How is your mind treating you?
    answer: Is your mind racing?
  pattern: * lose my mind *
    answer: What makes you feel you're losing your mind?
    answer: That sounds very distressing.
  pattern: *
    answer: Is something on your mind?

key: soul 4
  pattern: * my soul *
    answer: What's happening to your soul?
    answer: What does your soul need?
  pattern: *
    answer: Is this a matter of the soul?

key: spirit 3
  pattern: * my spirit *
    answer: How is your spirit?
    answer: Is your spirit troubled?
  pattern: *
    answer: goto soul

key: energy 3
  pattern: * no energy *
    answer: What's draining your energy?
    answer: How long have you had no energy?
    answer: What would give you energy?
  pattern: *
    answer: How is your energy level?
    answer: Is energy a problem?

key: motivation 3
  pattern: * no motivation *
    answer: What's affecting your motivation?
    answer: What would motivate you?
    answer: How long have you lacked motivation?
  pattern: *
    answer: Is motivation a challenge?
    answer: What motivates you?

key: focus 3
  pattern: * i can't focus *
    answer: What's distracting you?
    answer: How long have you had trouble focusing?
    answer: What would help you focus?
  pattern: *
    answer: Is focus a problem?
    answer: What helps you focus?

key: concentrate 3
  pattern: * i can't concentrate *
    answer: What's preventing concentration?
    answer: How long has this been happening?
  pattern: *
    answer: goto focus

key: distracted 3
  pattern: *
    answer: What's distracting you?
    answer: How do distractions affect you?
    answer: goto focus

key: racing 4
  pattern: * racing thoughts *
    answer: What are your thoughts racing about?
    answer: How do you slow them down?
    answer: How long have you had racing thoughts?
  pattern: * mind racing *
    answer: What's making your mind race?
    answer: This sounds exhausting.
  pattern: *
    answer: What's racing?

key: obsess 4
  pattern: * i obsess *
    answer: What do you obsess about?
    answer: How long have you been obsessing?
    answer: How does obsessing affect you?
  pattern: *
    answer: Are you obsessing over something?
    answer: Tell me about these obsessive thoughts.

key: ruminate 4
  pattern: *
    answer: What are you ruminating about?
    answer: How do you stop ruminating?
    answer: goto obsess

key: overthink 4
  pattern: * i overthink *
    answer: What do you overthink?
    answer: How does overthinking affect you?
    answer: What would help you think less?
  pattern: *
    answer: Are you an overthinker?
    answer: What are you overthinking?

key: worry 4
  pattern: * i worry *
    answer: What do you worry about?
    answer: How much time do you spend worrying?
    answer: Does worrying help you?
  pattern: *
    answer: What are you worried about?
    answer: goto worried

key: doubt 3
  pattern: * i doubt *
    answer: What do you doubt?
    answer: Why do you doubt (2)?
    answer: How does doubt affect you?
  pattern: *
    answer: What are you doubting?
    answer: Is doubt common for you?

key: confident 3
  pattern: * i am not confident *
    answer: What undermines your confidence?
    answer: Have you ever felt confident?
    answer: What would build your confidence?
  pattern: *
    answer: How is your confidence?
    answer: Is confidence an issue?

key: insecure 4
  pattern: * i am insecure *
    answer: What makes you feel insecure?
    answer: Where does this insecurity come from?
    answer: How long have you felt insecure?
  pattern: *
    answer: Tell me about your insecurity.
    answer: What triggers your insecurity?

key: self 4
  pattern: * myself *
    answer: Tell me more about yourself.
    answer: How do you see yourself?
    answer: What's your relationship with yourself?
  pattern: * self *
    answer: How do you feel about yourself?
    answer: Is your sense of self strong?

key: identity 4
  pattern: * my identity *
    answer: Tell me about your identity.
    answer: How do you define yourself?
    answer: Is your identity clear to you?
  pattern: *
    answer: Who are you?
    answer: How do you see yourself?

key: real 3
  pattern: * not real *
    answer: What doesn't feel real?
    answer: How long has this felt unreal?
  pattern: * feel real *
    answer: What would make things feel real?
  pattern: *
    answer: What is real to you?

key: exist 4
  pattern: * i don't exist *
    answer: What makes you feel you don't exist?
    answer: That sounds very distressing.
  pattern: *
    answer: What does existence mean to you?

key: belong 4
  pattern: * i don't belong *
    answer: Where do you feel you don't belong?
    answer: What would help you feel you belong?
    answer: Have you ever felt you belonged?
  pattern: *
    answer: Is belonging important to you?
    answer: Where do you feel you belong?

key: fit 3
  pattern: * i don't fit *
    answer: Where don't you fit?
    answer: Have you ever felt you fit in?
  pattern: *
    answer: goto belong

key: connect 4
  pattern: * i can't connect *
    answer: What's preventing connection?
    answer: Who do you want to connect with?
    answer: How long have you felt disconnected?
  pattern: *
    answer: Is connection important to you?
    answer: How do you connect with others?

key: disconnect 4
  pattern: * i feel disconnected *
    answer: From what or whom do you feel disconnected?
    answer: How long have you felt this way?
    answer: What would help you reconnect?
  pattern: *
    answer: goto connect

key: isolate 4
  pattern: * i isolate *
    answer: Why do you isolate yourself?
    answer: Does isolation help or hurt you?
    answer: How long have you been isolating?
  pattern: *
    answer: Are you isolating yourself?
    answer: goto alone

key: withdraw 4
  pattern: * i withdraw *
    answer: What makes you withdraw?
    answer: Who do you withdraw from?
    answer: Does withdrawing help?
  pattern: *
    answer: goto isolate

key: communicate 3
  pattern: * i can't communicate *
    answer: What's blocking communication?
    answer: Who do you want to communicate with?
  pattern: *
    answer: How is your communication?
    answer: Is communication difficult?

key: talk 3
  pattern: * i can't talk *
    answer: What can't you talk about?
    answer: Who can't you talk to?
  pattern: * no one to talk *
    answer: That sounds lonely.
    answer: I'm here to talk to.
  pattern: *
    answer: Who do you talk to?
    answer: Is talking helpful for you?

key: listen 3
  pattern: * no one listens *
    answer: That must feel frustrating.
    answer: I'm listening to you.
    answer: What do you want people to hear?
  pattern: *
    answer: Do you feel heard?
    answer: Is listening important to you?

key: hear 3
  pattern: * no one hears *
    answer: goto listen
  pattern: *
    answer: What do you want to be heard?

key: seen 3
  pattern: * no one sees *
    answer: Do you feel invisible?
    answer: What would being seen mean to you?
  pattern: * i want to be seen *
    answer: What does being seen mean to you?
    answer: Who do you want to see you?
  pattern: *
    answer: Is being seen important?

key: invisible 4
  pattern: * i feel invisible *
    answer: What makes you feel invisible?
    answer: Who doesn't see you?
    answer: How long have you felt invisible?
  pattern: *
    answer: Do you sometimes feel invisible?
    answer: What would visibility look like?

key: ignore 4
  pattern: * ignore me *
    answer: Who ignores you?
    answer: How does being ignored make you feel?
    answer: What would you like them to notice?
  pattern: * i ignore *
    answer: What do you ignore?
    answer: Why do you ignore (2)?
  pattern: *
    answer: Is ignoring a problem?

key: reject 5
  pattern: * reject me *
    answer: Who rejects you?
    answer: How does rejection feel?
    answer: Have you always feared rejection?
  pattern: * rejected *
    answer: Tell me about feeling rejected.
    answer: What happened?
  pattern: *
    answer: Is rejection a fear of yours?

key: abandon 5
  pattern: * abandon me *
    answer: Who has abandoned you?
    answer: Do you fear abandonment?
    answer: How does abandonment affect you?
  pattern: * abandoned *
    answer: Tell me about feeling abandoned.
    answer: Who abandoned you?
  pattern: *
    answer: Is abandonment a concern?

key: betray 5
  pattern: * betray me *
    answer: Who betrayed you?
    answer: What did they do?
    answer: How has the betrayal affected you?
  pattern: * betrayed *
    answer: Tell me about the betrayal.
    answer: How are you coping with being betrayed?
  pattern: *
    answer: Has someone betrayed you?

key: trust 4
  pattern: * i can't trust *
    answer: Why can't you trust?
    answer: Who has broken your trust?
    answer: What would help you trust again?
  pattern: * i don't trust *
    answer: What makes trust difficult?
    answer: Have you been hurt by trusting?
  pattern: * trust *
    answer: Is trust difficult for you?
    answer: Tell me about trust.

key: honest 3
  pattern: *
    answer: Is honesty important to you?
    answer: Are you being honest with yourself?

key: pretend 3
  pattern: * i pretend *
    answer: What do you pretend?
    answer: Why do you pretend?
    answer: Who are you pretending for?
  pattern: *
    answer: Is pretending common for you?
    answer: What are you pretending?

key: fake 4
  pattern: * i feel fake *
    answer: In what way do you feel fake?
    answer: Who is the real you?
    answer: What would being authentic look like?
  pattern: *
    answer: What feels fake?
    answer: goto pretend

key: mask 4
  pattern: * wear a mask *
    answer: What mask do you wear?
    answer: Why do you wear this mask?
    answer: What's behind the mask?
  pattern: *
    answer: Are you hiding behind a mask?

key: authentic 3
  pattern: *
    answer: What does authentic mean to you?
    answer: Are you being your authentic self?

key: true 3
  pattern: * true self *
    answer: What is your true self like?
    answer: Do you show your true self?
  pattern: *
    answer: What is true for you?

key: honest 3
  pattern: * i am not honest *
    answer: Who are you not honest with?
    answer: What are you dishonest about?
  pattern: *
    answer: Is honesty difficult?
    answer: What does honesty mean to you?

key: defensive 3
  pattern: *
    answer: What are you defending against?
    answer: Is defensiveness a pattern for you?

key: protect 4
  pattern: * i protect *
    answer: What are you protecting?
    answer: Why do you feel the need to protect?
  pattern: * protect myself *
    answer: What are you protecting yourself from?
    answer: Is this protection necessary?
  pattern: *
    answer: What needs protection?

key: boundaries 4
  pattern: * my boundaries *
    answer: Tell me about your boundaries.
    answer: Are your boundaries respected?
    answer: Do you have trouble setting boundaries?
  pattern: *
    answer: Are boundaries an issue for you?
    answer: How are your boundaries?

key: say 2
  pattern: * i can't say *
    answer: What can't you say?
    answer: Who can't you say this to?
  pattern: * say no *
    answer: Is it hard to say no?
    answer: What happens when you try to say no?
  pattern: *
    answer: What do you want to say?

key: express 3
  pattern: * i can't express *
    answer: What can't you express?
    answer: What blocks your expression?
  pattern: *
    answer: Is expression difficult for you?
    answer: How do you express yourself?

key: share 3
  pattern: * i can't share *
    answer: What can't you share?
    answer: What makes sharing difficult?
  pattern: *
    answer: Is sharing difficult for you?

key: open 3
  pattern: * i can't open up *
    answer: What prevents you from opening up?
    answer: Who do you want to open up to?
  pattern: *
    answer: Is being open difficult?
    answer: How do you feel about being open?

key: close 3
  pattern: * i close off *
    answer: Why do you close off?
    answer: What triggers you to close off?
  pattern: *
    answer: Do you tend to close yourself off?

key: shut 3
  pattern: * i shut down *
    answer: What causes you to shut down?
    answer: What happens when you shut down?
  pattern: *
    answer: goto close



key: programming 3
  pattern: * programming *
    answer: What are you trying to build or understand?
    answer: Which part of programming interests you most?
    answer: Is this about learning, solving a problem, or creating something?
    answer: What language or tools are you working with?
    answer: What has been the most difficult part so far?
  pattern: * code *
    answer: What should the code do?
    answer: Is the problem in the logic, the syntax, or the design?
    answer: What have you tried so far?
    answer: Tell me what happens when you run it.
  pattern: *
    answer: What do you enjoy about programming?
    answer: How did you get interested in coding?
    answer: What would you like to create next?

key: python 3
  pattern: * python *
    answer: What are you working on in Python?
    answer: Which Python concept are you trying to understand?
    answer: Is this a learning project or something practical?
    answer: What problem are you trying to solve with Python?
  pattern: *
    answer: What do you like about Python?
    answer: What have you built with it so far?

key: javascript 3
  pattern: *
    answer: Are you using JavaScript for the browser, the server, or both?
    answer: What are you trying to make with JavaScript?
    answer: Which part of JavaScript is giving you trouble?

key: technology 3
  pattern: *
    answer: What aspect of technology interests you?
    answer: Has technology made something in your life easier or harder?
    answer: What technology do you use every day?
    answer: What change in technology are you most curious about?

key: ai 3
  pattern: * artificial intelligence *
    answer: What interests you about artificial intelligence?
    answer: Are you thinking about how AI works or what it can do?
    answer: What would you like to understand about AI?
  pattern: * machine learning *
    answer: What are you learning about machine learning?
    answer: Are you interested in the theory, the code, or applications?
  pattern: *
    answer: What comes to mind when you think about AI?
    answer: Do you find artificial intelligence exciting, concerning, or both?

key: internet 3
  pattern: *
    answer: What do you usually do online?
    answer: Has something on the internet been on your mind?
    answer: How important is internet access in your daily life?

key: website 3
  pattern: *
    answer: What kind of website are you thinking about?
    answer: Are you using a website or trying to build one?
    answer: What makes a website useful to you?

key: phone 3
  pattern: *
    answer: How much time do you spend on your phone?
    answer: Is your phone helping you stay connected or distracting you?
    answer: What do you use your phone for most?

key: robot 3
  pattern: *
    answer: What interests you about robots?
    answer: Do you imagine robots helping people or replacing certain tasks?
    answer: What would you want a robot to be able to do?

key: game 3
  pattern: * video game *
    answer: What kind of games do you enjoy?
    answer: What makes a game memorable for you?
    answer: Do you prefer story, gameplay, exploration, or competition?
  pattern: * gaming *
    answer: How much does gaming matter in your life?
    answer: What have you been playing lately?
  pattern: *
    answer: What do you enjoy about games?
    answer: Do you prefer playing alone or with other people?
    answer: What makes you stop playing a game?

key: godot 3
  pattern: *
    answer: What are you making in Godot?
    answer: Is your challenge related to GDScript, scenes, nodes, or game design?
    answer: What kind of game would you like to finish?

key: minecraft 3
  pattern: *
    answer: What do you enjoy doing in Minecraft?
    answer: Do you prefer building, exploring, survival, or playing with friends?
    answer: What is the most interesting world you have created?

key: play 3
  pattern: *
    answer: What do you like to play?
    answer: Is playing a way for you to relax or to challenge yourself?
    answer: Who do you usually play with?

key: anime 3
  pattern: *
    answer: What do you enjoy about anime?
    answer: Is there a particular anime you have been thinking about?
    answer: Do you prefer character-driven stories or action?

key: manga 3
  pattern: *
    answer: What kind of manga do you enjoy?
    answer: Do you prefer reading manga or watching its adaptation?
    answer: What makes a story worth following for you?

key: movie 3
  pattern: *
    answer: What kind of films do you enjoy?
    answer: Do you prefer watching movies alone or with someone?
    answer: What makes a movie memorable to you?
    answer: Have you watched anything interesting recently?

key: music 3
  pattern: *
    answer: What kind of music do you usually listen to?
    answer: How does music affect your mood?
    answer: Do you listen to music while working or studying?
    answer: Is there a song that means something special to you?

key: book 3
  pattern: *
    answer: What are you reading at the moment?
    answer: What kind of books hold your attention?
    answer: Do you read mostly for knowledge or entertainment?
    answer: Is there a book that changed how you think?

key: read 3
  pattern: *
    answer: What do you enjoy reading?
    answer: Do you find it easy to concentrate while reading?
    answer: What makes you choose one book over another?

key: art 3
  pattern: *
    answer: What kind of art interests you?
    answer: Do you create art yourself or mostly appreciate it?
    answer: What makes something feel creative to you?

key: draw 3
  pattern: *
    answer: What do you like to draw?
    answer: Is drawing relaxing for you?
    answer: What would you like to improve in your drawing?

key: design 3
  pattern: *
    answer: What are you trying to design?
    answer: Do you care more about appearance, usability, or both?
    answer: What inspires your design choices?

key: cook 3
  pattern: *
    answer: What do you like to cook?
    answer: Do you enjoy experimenting with recipes?
    answer: What is the best thing you can make?

key: restaurant 3
  pattern: *
    answer: What do you look for in a good restaurant?
    answer: Do you prefer familiar places or trying somewhere new?
    answer: Who do you usually eat out with?

key: coffee 3
  pattern: *
    answer: Do you drink coffee often?
    answer: Is coffee part of your daily routine?
    answer: Do you prefer coffee, tea, or something else?

key: tea 3
  pattern: *
    answer: Do you enjoy drinking tea?
    answer: Is having tea a relaxing part of your day?
    answer: What kind of tea do you prefer?

key: sport 3
  pattern: *
    answer: Which sports do you enjoy watching or playing?
    answer: Is sport mainly entertainment or exercise for you?
    answer: Do you follow a particular team or athlete?

key: football 3
  pattern: *
    answer: Do you enjoy playing football or watching it?
    answer: Is there a team you support?
    answer: What do you enjoy most about football?

key: basketball 3
  pattern: *
    answer: Do you play basketball or follow it?
    answer: What do you enjoy about basketball?
    answer: Do you have a favorite team or player?

key: gym 3
  pattern: *
    answer: What do you want to achieve at the gym?
    answer: Do you enjoy training, or is it mostly a habit you maintain?
    answer: What helps you stay motivated to exercise?

key: study 3
  pattern: * i study *
    answer: What are you studying?
    answer: What part of studying do you find difficult?
    answer: How do you usually organize your study time?
  pattern: * studying *
    answer: What are you trying to learn?
    answer: Do you find the material interesting?
    answer: What would make studying easier for you?
  pattern: *
    answer: What role does studying play in your life?
    answer: Do you study better alone or with others?

key: exam 3
  pattern: *
    answer: Are you preparing for an exam?
    answer: What worries you most about the exam?
    answer: How confident do you feel about your preparation?
    answer: What do you usually do after an exam?

key: homework 3
  pattern: *
    answer: What assignment are you working on?
    answer: Is the difficulty understanding the topic or getting started?
    answer: How much time do you have to finish it?

key: professor 3
  pattern: *
    answer: How is your relationship with your professor?
    answer: Is the course meeting your expectations?
    answer: What do you find difficult about the class?

key: class 3
  pattern: *
    answer: What is your class like?
    answer: Do you enjoy the subject?
    answer: What makes a class interesting to you?

key: grade 3
  pattern: *
    answer: How important are grades to you?
    answer: Are you satisfied with your recent results?
    answer: Do grades reflect what you have learned?

key: learn 3
  pattern: *
    answer: What would you like to learn next?
    answer: What helps you learn something difficult?
    answer: Do you prefer learning from books, videos, or practice?

key: project 3
  pattern: * my project *
    answer: Tell me about your project.
    answer: What is the main goal of the project?
    answer: What is the biggest challenge right now?
    answer: What would count as finishing it successfully?
  pattern: *
    answer: Are you working on a project?
    answer: Do you prefer working alone or collaborating?

key: goal 3
  pattern: * my goal *
    answer: What makes this goal important to you?
    answer: What is the next step toward it?
    answer: What might prevent you from reaching it?
  pattern: *
    answer: What are you trying to achieve?
    answer: How do you decide which goals matter most?

key: weekend 3
  pattern: *
    answer: What do you usually do on weekends?
    answer: Do you prefer busy weekends or quiet ones?
    answer: Is there anything you are looking forward to this weekend?

key: holiday 3
  pattern: *
    answer: What does a good holiday look like to you?
    answer: Do you prefer traveling or staying home during holidays?
    answer: What holiday tradition do you enjoy?

key: vacation 3
  pattern: *
    answer: Where would you like to go on vacation?
    answer: Do you prefer relaxing trips or adventurous ones?
    answer: What makes a trip memorable?

key: travel 3
  pattern: *
    answer: Where would you like to travel?
    answer: Do you enjoy planning trips or being spontaneous?
    answer: What place has left the strongest impression on you?
    answer: Do you prefer traveling alone or with others?

key: city 3
  pattern: *
    answer: What do you like about the city where you live?
    answer: Would you rather live in a large city or a small town?
    answer: What makes a place feel like home?

key: weather 3
  pattern: *
    answer: What kind of weather do you enjoy most?
    answer: Does the weather change how you feel?
    answer: Which season suits you best?

key: rain 3
  pattern: *
    answer: Do you enjoy rainy weather?
    answer: What do you usually do when it rains?
    answer: Does rain bring back any memories?

key: morning 3
  pattern: *
    answer: Are you usually productive in the morning?
    answer: What is your morning routine like?
    answer: Do you enjoy waking up early?

key: night 3
  pattern: *
    answer: What do you usually do at night?
    answer: Do you feel more thoughtful at night?
    answer: Is nighttime peaceful or stressful for you?

key: routine 3
  pattern: *
    answer: What does a typical day look like for you?
    answer: Which part of your routine would you like to change?
    answer: Do routines help you feel organized?

key: clean 3
  pattern: *
    answer: Do you find cleaning relaxing or annoying?
    answer: Is there a task you keep postponing?
    answer: How do you keep your space organized?

key: shop 3
  pattern: *
    answer: Do you enjoy shopping?
    answer: Do you plan purchases or decide spontaneously?
    answer: What makes something worth buying?

key: buy 3
  pattern: * i want to buy *
    answer: What makes you interested in buying (2)?
    answer: Do you need it or simply want it?
    answer: What will you consider before purchasing it?
  pattern: *
    answer: What do you think about before buying something?

key: budget 3
  pattern: *
    answer: Do you have a budget in mind?
    answer: What expenses are hardest to manage?
    answer: How do you decide what is worth spending money on?

key: language 3
  pattern: *
    answer: Which language would you like to learn?
    answer: What do you find hardest about learning languages?
    answer: Do you enjoy speaking another language?

key: english 3
  pattern: *
    answer: How comfortable do you feel using English?
    answer: Are you learning English for study, work, or personal interest?
    answer: Which part of English would you like to improve?

key: german 3
  pattern: *
    answer: Are you learning German?
    answer: What do you find challenging about German?
    answer: Do you get opportunities to practice it?

key: write 3
  pattern: *
    answer: What are you trying to write?
    answer: Do you find writing easier when you plan first?
    answer: What do you want your writing to communicate?

key: create 3
  pattern: *
    answer: What would you like to create?
    answer: What usually inspires you to make something?
    answer: What is stopping you from starting?

key: idea 3
  pattern: *
    answer: Tell me more about that idea.
    answer: What made you think of it?
    answer: What would be the first step to explore it?

key: creative 3
  pattern: *
    answer: When do you feel most creative?
    answer: What helps you come up with new ideas?
    answer: Do you consider yourself a creative person?

key: photography 3
  pattern: *
    answer: What do you like photographing?
    answer: Do you take photos for memories or artistic expression?
    answer: What makes a photograph interesting to you?

key: friendship 3
  pattern: *
    answer: What do you value most in a friendship?
    answer: What makes it easy for you to trust a friend?
    answer: How do you usually maintain friendships?

key: social 3
  pattern: *
    answer: Do you enjoy social situations?
    answer: What makes socializing comfortable or uncomfortable for you?
    answer: Do you need time alone after being around people?

key: conversation 3
  pattern: *
    answer: What makes a conversation interesting to you?
    answer: Is it easy for you to start conversations?
    answer: What do you wish people asked you more often?

key: date 3
  pattern: *
    answer: What does a good date look like to you?
    answer: Do you find dating exciting or stressful?
    answer: What do you value when getting to know someone?

key: crush 3
  pattern: *
    answer: What do you like about this person?
    answer: How do you feel when you are around them?
    answer: Have you told them how you feel?
    answer: What would you hope happens between you?

key: romance 3
  pattern: *
    answer: What does romance mean to you?
    answer: What makes you feel cared for?
    answer: Do you prefer expressing affection through words or actions?

key: argument 3
  pattern: *
    answer: What started the argument?
    answer: What do you wish the other person understood?
    answer: Have you had a chance to discuss it calmly?

key: apologize 3
  pattern: *
    answer: What do you feel you need to apologize for?
    answer: What would a sincere apology mean in this situation?
    answer: Is it difficult for you to apologize?

key: boundary 3
  pattern: *
    answer: What boundary do you wish to establish?
    answer: What makes it difficult to communicate that boundary?
    answer: How would respecting this boundary change things?

key: lonely 3
  pattern: *
    answer: When do you feel loneliness most strongly?
    answer: What kind of connection are you missing?
    answer: Is there someone you would like to reach out to?

key: confidence 3
  pattern: *
    answer: What helps you feel confident?
    answer: In which situations do you doubt yourself?
    answer: What would you attempt if you felt more confident?

key: patience 3
  pattern: *
    answer: What is testing your patience?
    answer: Is waiting difficult for you?
    answer: What helps you stay patient?

key: habit 3
  pattern: *
    answer: What habit are you trying to build or change?
    answer: What usually triggers this habit?
    answer: What small change would make it easier?

key: customer 3
  pattern: *
    answer: What do you expect from good customer service?
    answer: Have you had a memorable customer experience?
    answer: What makes a business trustworthy?

key: business 3
  pattern: *
    answer: What kind of business are you thinking about?
    answer: Who would the customers be?
    answer: What problem would the business solve?

key: fun 3
  pattern: *
    answer: What do you do just for fun?
    answer: When was the last time you had a really enjoyable day?
    answer: What would you do if you had a completely free day?

key: laugh 3
  pattern: *
    answer: What usually makes you laugh?
    answer: Do you enjoy laughing with friends or watching comedy?
    answer: Has something made you laugh recently?

key: joke 3
  pattern: *
    answer: Do you enjoy silly jokes or clever humor?
    answer: What kind of humor makes you laugh?
    answer: Is humor important in your friendships?

key: pet 3
  pattern: *
    answer: Do you have a pet?
    answer: What animals do you enjoy being around?
    answer: What do you like about having an animal companion?

key: animal 3
  pattern: *
    answer: What is your favorite animal?
    answer: Have you ever had an animal companion?
    answer: What do you find interesting about animals?

key: cat 3
  pattern: *
    answer: Do you like cats?
    answer: Have you ever lived with a cat?
    answer: What do you find interesting about cats?

key: dog 3
  pattern: *
    answer: Do you like dogs?
    answer: Have you ever had a dog?
    answer: What qualities do you appreciate in dogs?

key: plant 3
  pattern: *
    answer: Do you enjoy taking care of plants?
    answer: Do you have a favorite kind of plant?
    answer: Does caring for something living feel rewarding to you?

key: car 3
  pattern: *
    answer: Are you interested in cars?
    answer: Do you enjoy driving?
    answer: What matters most to you in a car?

key: bus 3
  pattern: *
    answer: Do you use public transportation often?
    answer: What is your usual way of getting around?
    answer: Does commuting take much of your time?

key: age 3
  pattern: *
    answer: Does your age affect how you see your situation?
    answer: Do you feel your age matches your expectations of yourself?
    answer: What do you think changes as people grow older?

key: memory 3
  pattern: *
    answer: What makes this memory stand out?
    answer: Does remembering it make you feel happy, sad, or something else?
    answer: Why do you think this memory has stayed with you?

key: question 3
  pattern: *
    answer: What made you ask that question?
    answer: What are you hoping to understand?
    answer: Is there another question behind that one?

key: answer 3
  pattern: *
    answer: What kind of answer were you expecting?
    answer: Would a different answer change how you feel?
    answer: What do you think the answer might be?

key: how 3
  pattern: *
    answer: What part of it seems hardest to explain?
    answer: What have you considered so far?
    answer: What would you like to happen next?

key: goodbye 3
  pattern: *
    answer: Goodbye. I hope the rest of your day goes well.
    answer: Take care. We can continue another time.
    answer: Until next time. Thank you for the conversation.

"""
