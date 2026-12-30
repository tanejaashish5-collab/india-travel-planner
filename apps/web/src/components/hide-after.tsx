"use client";

import { useSyncExternalStore, type ReactNode } from "react";

const subscribeNever = () => () => {};

/**
 * Renders its children until `at` (ISO timestamp), then nothing. Village pages
 * are cached for 30 days, so the server alone cannot drop a lapsed block on
 * time; the browser does it. The HTML keeps the block until the page regenerates.
 */
export function HideAfter({ at, children }: { at: string; children: ReactNode }) {
  const lapsed = useSyncExternalStore(
    subscribeNever,
    () => Date.parse(at) < Date.now(),
    () => false,
  );
  return lapsed ? null : <>{children}</>;
}
