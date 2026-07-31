---
name: building-embedded-rust
description: Use when designing, implementing, reviewing, or validating Rust firmware for bare-metal, Embassy, RTOS, or embedded Linux targets.
---

# Building Embedded Rust

## Overview
Deliver firmware with explicit memory, timing, concurrency, hardware, boot, and update evidence.

## Inputs
- Target MCU or Linux device
- Board and probe
- Peripheral and timing requirements
- Boot and update architecture

## Workflow
1. Separate host logic, target-specific code, HAL, board support, and unsafe boundaries.
2. Define target triple, linker script, memory map, panic strategy, allocator policy, and flash/RAM budgets.
3. Model peripheral ownership, interrupts, DMA, shared state, task priorities, watchdogs, and power states.
4. Test pure logic on the host and compile all supported targets.
5. Record emulation, flash, boot, functional, timing, fault-injection, and HIL evidence separately.
6. Secure boot and updates with signed images, anti-rollback, recovery mode, key rotation, and field observability.

## Required output
- Firmware architecture
- Memory and timing budgets
- Safety and unsafe review
- Hardware evidence matrix
- Release decision

## Stop conditions
- Stop before destructive, irreversible, privileged, or production actions that lack explicit approval.
- Mark every unavailable or unexecuted check; never convert absence of evidence into a pass.

## Common mistakes
- Claiming target success from host tests
- Unbounded async tasks
- No recovery path for interrupted updates
