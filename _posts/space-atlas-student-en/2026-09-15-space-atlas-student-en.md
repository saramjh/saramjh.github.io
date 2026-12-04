---
title: "Space Atlas: 3D Interactive Astronomy Reference for Students"
description: "An open-source interactive astronomy reference covering 27 topics from a 3D solar system to Newton's cannonball orbital simulation, Moon phases, eclipses, and black holes."
date: 2026-09-15
modified: 2026-11-23
last_modified_at: 2026-11-23
permalink: /space-atlas-student-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /space-atlas-student/
tags: ["astronomy", "space-science", "3D-simulation", "ThreeJS", "interactive-learning", "open-source", "STEM-education", "NASA"]
image: /space-atlas-student-en/space-atlas-hero.png
image_width: 1280
image_height: 820
---

# Space Atlas: 3D Interactive Astronomy Reference

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.95rem;">
  <strong>한국어 버전:</strong> 이 글의 한국어 원문은 <a href="/space-atlas-student/"><strong>Space Atlas: 3D 인터랙티브 우주 과학 아틀라스</strong></a>에서 확인하실 수 있습니다.
</p>

<img src="space-atlas-hero.png" width="1280" height="820" alt="Space Atlas 3D Solar System Model">

> **"Why do textbook diagrams of the Solar System distort actual orbital scales?"**  
> **"Are Earth's seasons caused by distance from the Sun, or by axial tilt?"**

When students learn astronomy, the two biggest hurdles are the **unimaginable physical scale** of space and the **persistent misconceptions created by flat textbook illustrations**.

[Launch Space Atlas](https://spaceatlasedu.org/)

## Try the interactive astronomy tools directly

* [Moon Phase Simulator — interactive Sun-Earth-Moon model](https://spaceatlasedu.org/moon/phases/)
* [Seasons Simulator — compare Earth's 23.5° tilt with 0° tilt](https://spaceatlasedu.org/earth/seasons/)
* [Mars Weight Calculator — compare your weight on every planet](https://spaceatlasedu.org/solar-system/gravity-comparison/)
* [Age on Other Planets Calculator — convert your Earth age using each planet's orbital period](https://spaceatlasedu.org/solar-system/orbital-periods/)
* [Interactive Planet Size Comparison — Earth vs Jupiter, Mars, Venus, and more](https://spaceatlasedu.org/solar-system/planet-size-comparison/)
* [Solar System Scale Model — calculate real planet distances](https://spaceatlasedu.org/solar-system/distance-scale/)
* [Exoplanet Transit Simulator — move a planet across a star and read the light curve](https://spaceatlasedu.org/exoplanets/transit-method/)
* [Tidal Locking Simulator — why we always see nearly the same side of the Moon](https://spaceatlasedu.org/moon/tidal-locking/)

Built to solve these problems, **Space Atlas (Student Reference)** is an interactive astronomy encyclopedia where students manipulate simulation variables, rotate 3D viewpoints, and discover physical relationships firsthand.

---

## Core Modules and Visual Experiments

Space Atlas organizes **27 core astronomy topics** into four primary clusters.

### 1. Moon Phases and Eclipses Interactive Lab
<img src="space-atlas-moon-phases.png" width="1280" height="820" alt="Moon Phases 3D Model">

* **Synchronized System View and Earth View**:
  * Dragging the Moon's orbit in the left 3D viewport updates the right 2D canvas in real time, rendering the illuminated fraction seen from Earth (crescent, quarter, gibbous, full).
  * Students visually contrast the sunlit physical hemisphere with the apparent shape seen by an observer on Earth.

### 2. Newton's Cannonball Orbital Simulator
<img src="space-atlas-gravity-orbits.png" width="1280" height="820" alt="Newton Cannonball Gravity and Orbits Simulation">

* **Real-Time 2D Canvas Physics**:
  * Addresses the question: "Why do planets not crash into the Sun?"
  * Testing different launch velocities reveals:
    * **Sub-orbital speed**: The cannonball falls back to Earth.
    * **Orbital speed (~7.9 km/s)**: A stable circular orbit forms around Earth.
    * **Escape velocity**: The trajectory becomes hyperbolic, escaping Earth's gravitational field.

### 3. Planetary Scale Lab
* True planetary diameter ratios (e.g., how many Earths fit inside Jupiter).
* True distance ratios (1 AU scale) compared against compressed textbook layouts using an interactive slider.

### 4. Deep Space and Exoplanets
* **Exoplanet Transit Method**: Dragging a planet across a star plots real-time light curve dips.
* **Star Life Cycle**: Interactive paths showing how stellar mass determines white dwarf vs. supernova vs. black hole outcomes.
* **Earth's Galactic Address**: Step-by-step cosmic zoom from the Local Group down to the Orion Arm.

---

## Epistemic Learning Structure (NGSS-Aligned)

Every topic adheres to a 7-step learning framework designed to build scientific intuition:

1. **Question**: Starts with an intuitive question ("Why is Venus hotter than Mercury?").
2. **Visual Model**: Interactive 3D Three.js scene or 2D physics canvas.
3. **What's Simplified**: Explicitly discloses model limitations (e.g., *"Earth-Moon distance is compressed by 30x for screen readability"*), preventing students from confusing models with reality.
4. **Measurable Facts**: Quantifiable values such as orbital periods, surface temperatures, and escape velocities.
5. **Misconception Check**: An interactive, self-grading quiz addressing common intuitive traps.
6. **Evidence**: Direct reference links to NASA Science, JPL Education, and ESA data.
7. **Next Exploration**: Continuous learning loop recommending the next logical topic in the series (e.g., Moon Phases -> Eclipses -> Tides).

---

## Recommended Use Cases

* **K-12 Students and Science Educators**:
  * Classroom visualization tool for digital whiteboards and tablets during lessons on lunar phases, seasons, and planetary scales.
* **Astronomy Beginners and Curious Learners**:
  * Visual exploration of astrophysics without complex mathematics.
* **Web Developers and WebGL Enthusiasts**:
  * Reference implementation of a high-performance, zero-dependency 3D educational web application using pure Three.js (ES Modules), Canvas API, and a custom Python static site builder (`build.py`).

---

## Where educators can explore the models

[NCASE's public Programs directory](https://ncase.org/programs/) lists Space Atlas's interactive Moon-phase and Earth-season models. Educators can follow its link to examine the live tools and decide whether they fit a lesson.

I also published a [Grades 4–8 Moon-phases activity on Share My Lesson](https://sharemylesson.com/teaching-resource/moon-phases-predict-test-explain-interactive-grades-4-8-lesson-412086). Students predict the Moon's appearance, test it in the simulator, then explain what they observed. The [related developer case study](/space-atlas-education-resource-paths-en/) describes the work behind both public resources.

For a separate Earth-seasons investigation, the [12–15 minute zero-tilt worksheet guide](/earth-seasons-no-tilt-experiment-en/) explains how to hold the orbit positions fixed while changing only axial tilt.

*Original source pages checked November 13, 2026. A directory listing does not establish institutional endorsement or measured classroom outcomes.*

## Technical Highlights

* **Zero-Dependency Architecture**: No Node.js build overhead; uses standard Python stdlib for builds, keeping CI/CD pipeline execution under 20 seconds.
* **Instant Topic Search**: Pressing `/` opens an instant search modal that filters all 27 topics locally.
* **Responsive Touch Controls**: Full support for mobile and tablet touch gestures across all simulations.

---

## Links

* **Space Atlas Website**: [https://spaceatlasedu.org/](https://spaceatlasedu.org/)
* **GitHub Repository**: [https://github.com/saramjh/space_atlas_student](https://github.com/saramjh/space_atlas_student)
