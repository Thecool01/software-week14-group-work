import { describe, it, expect } from 'vitest';
import { rooms } from '@/data/rooms';
import { checkAvailability, MAX_BOOKING_MINUTES, SIMULATED_NOW_MINUTES } from '@/lib/availability';
import { getExplanationReasonCode } from '@/lib/availabilityExplanation';
import { checkCommonAvailability } from '@/lib/commonAvailability';

// Regression tests for Issue #2: feedback for durations around the 120-minute limit.
// Uses only the fictional fixtures; the simulated current time is 12:00 (720).
const a101 = rooms.find((room) => room.id === 'room-a101')!;
const c310 = rooms.find((room) => room.id === 'room-c310')!;
const NOW = SIMULATED_NOW_MINUTES;

describe('Duration feedback (Issue #1 / #2)', () => {
  it('121 minutes: rejected with requested duration, limit and how much to shorten', () => {
    // 14:00–16:01 avoids every A101 booking, so the duration is the only reason.
    const result = checkAvailability(a101, 840, 961, NOW);
    expect(result.available).toBe(false);
    expect(result.reasons).toEqual([
      'Booking cannot be longer than 120 minutes. You requested 121 minutes; shorten it by 1 minute.',
    ]);
    expect(result.reason).toBe(result.reasons[0]);
  });

  it('121 minutes: still maps to the DURATION_LIMIT reason code', () => {
    expect(getExplanationReasonCode(checkAvailability(a101, 840, 961, NOW))).toBe('DURATION_LIMIT');
    expect(checkCommonAvailability({ startTime: '14:00', duration: '121', blocked: false })).toEqual({
      available: false,
      reasonCode: 'DURATION_LIMIT',
      message: 'Booking cannot be longer than 120 minutes. You requested 121 minutes; shorten it by 1 minute.',
    });
  });

  it('uses the plural form when more than one minute over the limit', () => {
    const result = checkAvailability(a101, 840, 1020, NOW);
    expect(result.reasons[0]).toBe(
      'Booking cannot be longer than 120 minutes. You requested 180 minutes; shorten it by 60 minutes.'
    );
  });

  it('120 minutes: still available with no duration message', () => {
    const result = checkAvailability(a101, 840, 840 + MAX_BOOKING_MINUTES, NOW);
    expect(result.available).toBe(true);
    expect(result.reasons).toEqual([]);
    expect(result.reason).toBe('Room is available for the selected interval.');
  });

  it('0 minutes: invalid interval message, not a duration message', () => {
    const result = checkAvailability(a101, 900, 900, NOW);
    expect(result.available).toBe(false);
    expect(getExplanationReasonCode(result)).toBe('INVALID_INTERVAL');
    expect(result.reasons.some((r) => r.startsWith('Booking cannot be longer'))).toBe(false);
  });

  it('overlap, blocked room and adjacent intervals are unchanged', () => {
    expect(getExplanationReasonCode(checkAvailability(a101, 810, 870, NOW))).toBe('OVERLAP');
    expect(getExplanationReasonCode(checkAvailability(c310, 840, 900, NOW))).toBe('ROOM_BLOCKED');
    // Touching A101's 13:00–14:00 booking at both ends is allowed.
    expect(checkAvailability(a101, 840, 900, NOW).available).toBe(true);
    expect(checkAvailability(a101, 750, 780, NOW).available).toBe(true);
  });

  it('does not change fixture bookings when rejecting a long request', () => {
    const before = JSON.stringify(rooms);
    checkAvailability(a101, 840, 961, NOW);
    checkAvailability(a101, 700, 1000, NOW);
    expect(JSON.stringify(rooms)).toBe(before);
  });
});
