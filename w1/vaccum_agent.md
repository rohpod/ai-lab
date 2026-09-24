# Algorithm

State = (A, B, loc)   where A, B ∈ {Dirty, Clean}, loc ∈ {A, B}

--- Simple Reflex Agent ---
1. Set A=Dirty, B=Dirty, loc='A'
2. Repeat a fixed number of times N:
     a. status = dirt status of room at loc
     b. If status == Dirty: Suck (clean current room)
     c. Else: Move to the other room

--- Goal-Based Agent ---
1. Set A=Dirty, B=Dirty, loc='A'
2. Define Goal = (A==Clean AND B==Clean)
3. Repeat while NOT Goal:
     a. status = dirt status of room at loc
     b. If status == Dirty: Suck
     c. Else: Move to the other room
4. When Goal becomes True, loop stops automatically — print "Goal reached"

# Pseudocode

## Simple Reflex Agent
BEGIN
  A ← Dirty, B ← Dirty, loc ← 'A'

  REPEAT 4 times:
      status ← dirt status of room at loc
      IF status = Dirty THEN
          SUCK (clean current room)
      ELSE
          MOVE to the other room
      END IF
  END REPEAT
END

## Goal Based Agent
BEGIN
  A ← Dirty, B ← Dirty, loc ← 'A'
  GOAL ← (A = Clean) AND (B = Clean)

  WHILE NOT GOAL:
      status ← dirt status of room at loc
      IF status = Dirty THEN
          SUCK (clean current room)
      ELSE
          MOVE to the other room
      END IF
      GOAL ← (A = Clean) AND (B = Clean)
  END WHILE

  PRINT "Goal reached — stop"
END
