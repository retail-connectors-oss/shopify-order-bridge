"""shopify-order-bridge: open-source Shopify webhook verification adapter."""

from __future__ import annotations

TARGET_SINK = 'oss_shopify_order_bridge_sink'


def run_shopify_order_bridge(records: list[dict[str, object]]) -> dict[str, int]:
  """Normalizes public community webhook samples rows into local benchmark output streams."""
  accepted = sum(1 for row in records if row)
  return {"accepted": accepted, "skipped": len(records) - accepted}
