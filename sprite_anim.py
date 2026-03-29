#!/usr/bin/env python3
"""Sprite animator — frame-based animation with state transitions."""
import sys, time

class Animation:
    def __init__(self, name, frames, fps=10, loop=True):
        self.name = name; self.frames = frames; self.fps = fps; self.loop = loop
        self.duration = len(frames) / fps
    def frame_at(self, t):
        idx = int(t * self.fps)
        if self.loop: idx %= len(self.frames)
        else: idx = min(idx, len(self.frames) - 1)
        return self.frames[idx]

class Animator:
    def __init__(self):
        self.animations = {}; self.current = None; self.time = 0; self.transitions = {}
    def add(self, anim):
        self.animations[anim.name] = anim
        if not self.current: self.current = anim.name
    def add_transition(self, from_anim, to_anim, condition):
        self.transitions.setdefault(from_anim, []).append((to_anim, condition))
    def play(self, name):
        if name in self.animations and name != self.current:
            self.current = name; self.time = 0
    def update(self, dt, context=None):
        self.time += dt
        context = context or {}
        for to_anim, condition in self.transitions.get(self.current, []):
            if condition(context): self.play(to_anim); break
    def current_frame(self):
        if self.current and self.current in self.animations:
            return self.animations[self.current].frame_at(self.time)
        return "?"

if __name__ == "__main__":
    animator = Animator()
    animator.add(Animation("idle", list("🧍🧍🧍🧎"), fps=2))
    animator.add(Animation("walk", list("🚶🚶‍♂️🚶🚶‍♂️"), fps=4))
    animator.add(Animation("run", list("🏃🏃‍♂️🏃🏃‍♂️"), fps=8))
    animator.add(Animation("jump", list("🤸⬆️🤸"), fps=6, loop=False))
    animator.add_transition("idle", "walk", lambda c: c.get("moving"))
    animator.add_transition("walk", "idle", lambda c: not c.get("moving"))
    animator.add_transition("walk", "run", lambda c: c.get("speed", 0) > 5)
    animator.add_transition("run", "walk", lambda c: c.get("speed", 0) <= 5)
    scenarios = [({}, 5), ({"moving": True, "speed": 3}, 5),
                 ({"moving": True, "speed": 8}, 5), ({"moving": False}, 5)]
    for ctx, ticks in scenarios:
        for _ in range(ticks):
            animator.update(0.1, ctx)
        print(f"  State: {animator.current:>5} Frame: {animator.current_frame()} ctx={ctx}")
