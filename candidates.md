# Toaster excuse — 40 candidates (4 angles x 10)

Brief: exactly one English line, 160 characters or fewer, first-person toaster
voice, no quotation marks around the whole line, concrete petty detail
(crumb tray / setting / owner habit), punchline in the back half.

## A. Emotional motive
1. I held your sourdough down 47 extra seconds because at 7:12 you called the kettle "good boy" and never once thanked me.
2. You have praised the air fryer 9 times this week; I burned your rye at 6:58 just to hear you say my name again.
3. I kept the bagel past setting 4 because since March you've only touched my lever like I was a light switch, not family.
4. At 7:03 I cremated your brioche; the microwave gets a beep, a light, a song, and I get crumbs and silence.
5. I blackened both slices at 6:41 because you feed the cat from a blue bowl before you even look at my crumb tray.
6. Sorry, I held on 38 seconds too long; since the espresso machine arrived, nobody has said good morning to me.
7. I burned your toast at 7:26 because you whisper to the sourdough starter like it has feelings and I apparently don't.
8. You set me to 5, left for the shower, and I panicked: 2 slices of charcoal were the only way you'd come back.
9. I kept your muffin down 51 seconds because I'm tired of being the warm-up act for butter.
10. At 6:17 I torched your white bread; eleven years of golden work and you still introduce me as "the cheap one."

## B. Concrete time / number
11. Setting 3 means 2 minutes, not "until your Zoom ends"; at 7:44 your toast filed for divorce and took the smoke with it.
12. You pressed me down at 7:02, answered 14 emails, and expected setting 6 to respect your calendar more than physics.
13. My crumb tray has 214 crumbs from 2023; at 7:09 I finally returned one slice as a formal complaint.
14. I was set to 4, you added frozen waffle math, and at 6:53 breakfast became the control group.
15. Two slices, setting 7, 96 seconds: I didn't burn breakfast, I followed your instructions with unusual loyalty.
16. At 7:18 you hit reheat twice; the second push told me golden was a rumor and charcoal was the assignment.
17. You left me on 5 for 3 mornings straight, so today at 7:31 I promoted your toast to evidence.
18. My dial says 6, my manual says don't, and at 6:47 your bagel learned which of us you actually listen to.
19. I popped at 7:04, you shoved it back for "10 more seconds," and 90 seconds later we both had regrets.
20. Since 2019 you've emptied my tray 0 times; this morning's smoke was just compound interest.

## C. Named prop
21. Your fork was already in the slot at 7:11; I burned the toast so you'd stop using me as an electrical outlet.
22. I blackened your sourdough because the butter knife gets washed nightly and my crumb tray hasn't seen water since Easter.
23. At 6:36 you put cheese on setting 5; I wasn't making breakfast, I was preventing a dairy fire with a lid.
24. The blue mug gets refilled, the cat gets salmon, and I get one frozen bagel at 7:20 — so yes, charcoal.
25. I held your rye 44 seconds because you keep storing spare batteries and a screwdriver in my second slot.
26. You balanced a phone on my warm top at 7:08, so I made smoke until you remembered I'm not a charging station.
27. My lever is bent from your 6:59 elbow, my tray rattles with 3 raisin corpses, and still you blame the dial.
28. I burned it at 7:15 because your avocado was already brown and I refused to be the only honest thing at breakfast.
29. The smoke alarm got fresh batteries in June; I got a fork, setting 6, and a slice of last week's fruitcake.
30. At 7:27 I cremated the crumpet you forgot; even the butter dish saw it coming and said nothing.

## D. Identity twist
31. I'm not a toaster, I'm a 900-watt sauna for bread, and at 7:06 your slice booked the full charcoal treatment.
32. Call me a crematorium with 2 slots: at 6:49 your toast checked in golden and left as a family heirloom.
33. I identify as a tanning bed for sourdough; setting 5 at 7:13 was just your bread chasing a deeper bronze.
34. I'm the kitchen's smallest fireplace, and at 7:22 your bagel finally respected the open-flame policy.
35. Technically I'm a bread elevator: I took your toast up at 7:01, panicked, and sent it to the basement.
36. I'm not broken, I'm a smoke machine for a 1-person brunch, and at 6:58 the special effects were free.
37. I work security now: at 7:17 I detained your toast 40 extra seconds because it looked suspiciously pale.
38. I'm a part-time dragon with a crumb tray; setting 6 at 7:10 was me exhaling after you poked me with a fork.
39. Consider me a marriage counselor: at 6:44 I kept you and your sourdough together until something finally got hot.
40. I'm an art critic, not an appliance: at 7:29 your white bread needed contrast, texture, and a tragic ending.

## Initial screen (oneline_score.py, top of 40)
- 82 pts (9 lines): #1 kettle "good boy" (119B), #7 starter feelings (117B),
  #28 avocado honest (114B), #5 cat blue bowl / crumb tray (112B),
  #2 air fryer name again (111B), #10 "the cheap one" (110B),
  #27 raisin corpses (107B), #18 dial vs manual (104B), #37 security pale (104B)
- 78 pts: #11 Zoom divorce (119B)
- 72 pts: #8 shower come back (109B)
- 70 pts: #13 214 crumbs formal complaint, #20 compound interest,
  #12 14 emails physics, #19 "10 more seconds" regrets, #21 fork outlet, others
- Bottom half (<=68, cut): #29, #25, #38, #4, #3, #15, #6, #22, #9 (51-68 pts)

## Pairwise elimination (16 -> 8 -> 4 -> final 2)
Round of 16:
- #1 beats #21: specific grudge beats common fork-in-slot gag.
- #19 beats #7: owner's "10 more seconds" habit is a real cause; starter is cute but causeless.
- #28 beats #12: brown avocado image beats generic email/work joke.
- #20 beats #5: compound-interest crumb tray is crisper than cat-bowl jealousy.
- #13 beats #2: 214 crumbs + formal complaint beats common appliance jealousy.
- #10 beats #8: "the cheap one" insult lands harder than shower abandonment.
- #27 beats #11: bent lever, raisin corpses, dial blame = denser toaster detail than divorce metaphor.
- #37 beats #18: detained-for-being-pale punchline beats manual cleverness.

Quarterfinals (8 -> 4):
- #1 beats #37: kettle praised, toaster never thanked = motive + heart; security is one-note.
- #19 beats #27: clear cause (owner shoved it back) + mutual-regret tail; #27 is a complaint list, no excuse.
- #28 beats #10: surprising honest-avocado image beats generic cheap-appliance insult.
- #13 beats #20: 214 crumbs from 2023 + returned slice is more concrete than smoke metaphor.

Semifinals (4 -> 2):
- #1 beats #13: emotional motive, clock time, named prop, back-half twist; formal complaint is a familiar bureaucratic joke.
- #19 beats #28: owner-caused burn with 7:04 / 10 / 90-second numbers; avocado wit does not explain the burn.

Final: #1 vs #19
- #19 is the cleanest joke structure, but re-toast regret is a common owner-habit angle.
- #1 wins: specific petty grudge (kettle called "good boy"), 47 extra seconds,
  7:12 clock time, sourdough prop, emotional twist in the last clause.

## Final polish (compress ~10% without losing detail, add brief's crumb tray)
Original #1 (119 bytes):
I held your sourdough down 47 extra seconds because at 7:12 you called the kettle "good boy" and never once thanked me.

Final (121 bytes, denser: sourdough + 47s + 7:12 + kettle + full crumb tray + unthanked tail):
I held your sourdough 47 extra seconds: at 7:12 you called the kettle 'good boy' while my crumb tray sat full, unthanked.
