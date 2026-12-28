# Review-1 · Presentation and recording guide

The private faculty-template draft contains 12 slides with the speaker notes below. The technical content is ready. Complete the personal fields on slide 1 privately. Keep the registration number, slot, photo and video URL out of this public repository.

The script has approximately 530 words. At 120 words per minute it takes about 4 minutes 25 seconds before pauses. Start times below are rehearsal estimates. Keep the presenter’s face visible throughout. Check the actual duration after recording.

[Base page and attribution](../base-paper.md) · [Nine studies and ten IEEE references](../literature-review.md) · [Architecture](../research-gap.md) · [Source counts](scores.md)

## 0:00 · Slide 1 · Opening

Hi, I’m Ankur Yadav. My project looks at a question that matters before a wheelchair user enters a passage. Can they get all the way through, even when different obstacles leave gaps in different places?

## 0:18 · Slide 2 · Base study

My starting point is a 2026 paper by Abdul Hafez in Mathematics. It uses a camera and a neural network to steer a wheelchair along a corridor. When an obstacle appears, a controller takes over to avoid it. The author reported fifteen successful avoidance trials. My question is different. Can we assess the whole visible passage before anyone starts moving?

## 0:48 · Slide 3 · Problem and objective

Imagine a wheelchair that needs eighty centimetres of clearance. A ninety-centimetre opening is wide enough. Move the same obstacle to the centre, and you might get two gaps of forty-five centimetres each. The total free space stays the same, but the chair cannot use either opening. That is why we need to preserve the location of free space.

## 1:17 · Slide 4 · Navigation studies

I reviewed nine additional studies. The first group covers indoor landmarks, outdoor wheelchair navigation and building surveys. Cui and colleagues already planned routes using multiple sensors. I wanted to see what we could assess from a single fixed camera.

## 1:36 · Slide 5 · Visual mapping

The second group looked at mapping. Morra and colleagues estimated sidewalk width from smartphone footage. Other teams identified sidewalk features in images. Those techniques can locate an opening. We also need to know whether that opening connects to the next one.

## 1:57 · Slide 6 · User needs and uncertainty

The last group highlights uncertainty. Some models struggled to identify curbs, and people with different mobility needs rated the same barriers differently. So I use adjustable dimensions and treat the result as a geometric estimate. It cannot predict personal comfort.

## 2:17 · Slide 7 · Research gap and method

I model the chair as a circle and add five centimetres on each side. The algorithm measures the distance to the nearest obstacle or wall and searches for a connected route. It checks hidden areas twice, first treating them as blocked and then as open. If the answer depends on hidden ground or a small measurement error, the system reports uncertainty.

## 2:47 · Slide 8 · Architecture

Here is the system architecture. The camera and an empty reference image produce an overhead map. Each cell represents free, blocked or unknown ground. Our experiment begins at this grid. That isolates the route algorithm while leaving camera accuracy for separate physical tests.

## 3:09 · Slide 9 · Implementation and results

I tested one hundred and sixty simulated cases. Sixty were blocked. Our local check incorrectly cleared forty-four of them. Adding up free width incorrectly cleared twenty-four. Connected search made no false clearances, but it withheld half of all answers. To compare fairly, I checked the seventy-eight cases where both width methods gave a definite answer. Connected search corrected twenty-two errors and introduced none. Its processing time was about twenty-five milliseconds at the ninety-fifth percentile. Adding our AI model to these schematic images reduced coverage further, so I kept it optional.

## 3:54 · Slide 10 · References 1–5

These references cover the base paper and the earlier navigation and mapping methods.

## 4:00 · Slide 11 · References 6–10

The remaining studies explain the limitations of image recognition and the importance of individual mobility needs.

## 4:08 · Slide 12 · Closing

The main finding is that checking a continuous route helped on these simulated layouts. Before anyone relies on camera measurements, we still need to test real passages and account for turning space. Thank you.
