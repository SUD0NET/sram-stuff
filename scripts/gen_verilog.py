#!/bin/env python3
# SPDX-License-Identifier: Apache-2.0
import amaranth as _ama
from amaranth.lib import wiring as _wrg
from amaranth.back import verilog


class SPWrapper(_wrg.Component):
    def __init__(self, *,
        address_size: int, word_size: int, we_size: int,
        prefix: str,
    ):
        super().__init__({
            "a": _wrg.In(address_size),
            "d": _wrg.In(word_size),
            "q": _wrg.Out(word_size),
            "we": _wrg.In(we_size),
            "clk": _wrg.In(1),
        })
        self._prefix = prefix

    def elaborate(self, platform):
        prefix = self._prefix

        words = int(2**len(self.a))
        word_size = len(self.d)
        cell_name = f"{prefix}Block_{words}x{word_size}"

        m = _ama.Module()

        m.submodules.mem = _ama.Instance(cell_name, **{
            "i_a": self.a,
            "i_d": self.d,
            "o_q": self.q,
            "i_we": self.we,
            "i_clk": self.clk,
        })

        return m


class DPWrapper(_wrg.Component):
    def __init__(self, *,
        address_size: int, word_size: int, we_size: int,
        prefix: str,
    ):
        super().__init__({
            "a1": _wrg.In(address_size),
            "d1": _wrg.In(word_size),
            "q1": _wrg.Out(word_size),
            "we1": _wrg.In(we_size),
            "clk1": _wrg.In(1),

            "a2": _wrg.In(address_size),
            "d2": _wrg.In(word_size),
            "q2": _wrg.Out(word_size),
            "we2": _wrg.In(we_size),
            "clk2": _wrg.In(1),
        })

        self._prefix = prefix

    def elaborate(self, platform):
        prefix = self._prefix

        words = int(2**len(self.a1))
        word_size = len(self.d1)
        cell_name = f"{prefix}Block_{words}x{word_size}"

        m = _ama.Module()

        m.submodules.mem = _ama.Instance(cell_name, **{
            "i_a1": self.a1,
            "i_d1": self.d1,
            "o_q1": self.q1,
            "i_we1": self.we1,
            "i_clk1": self.clk1,

            "i_a2": self.a2,
            "i_d2": self.d2,
            "o_q2": self.q2,
            "i_we2": self.we2,
            "i_clk2": self.clk2,
        })

        return m


class TestChip(_wrg.Component):
    def __init__(self, *, variant: str):
        super().__init__({
            "a": _wrg.In(9),
            "d": _wrg.In(16),
            "we": _wrg.In(4),

            "q": _wrg.Out(8),
            "q_idx": _wrg.In(range(1 + 2 + 4 + 2*(1 + 2 + 4))),

            "clk1": _wrg.In(1),
            "clk2": _wrg.In(1),
        })
        self._variant = variant

    def elaborate(self, platform):
        variant = self._variant

        m = _ama.Module()

        m.submodules.sp1 = sp1 = SPWrapper(address_size=7, word_size=8, we_size=1, prefix=("SP6T" + variant))
        m.submodules.sp2 = sp2 = SPWrapper(address_size=8, word_size=16, we_size=2, prefix=("SP6T" + variant))
        m.submodules.sp3 = sp3 = SPWrapper(address_size=9, word_size=32, we_size=4, prefix=("SP6T" + variant))

        m.submodules.dp1 = dp1 = DPWrapper(address_size=7, word_size=8, we_size=1, prefix=("DP8T" + variant))
        m.submodules.dp2 = dp2 = DPWrapper(address_size=8, word_size=16, we_size=2, prefix=("DP8T" + variant))
        m.submodules.dp3 = dp3 = DPWrapper(address_size=9, word_size=32, we_size=4, prefix=("DP8T" + variant))

        # Latch d in d32h on d32h_latch
        _ama.ClockDomain("d32h", reset_less=True)

        d32h = _ama.Signal(16, reset_less=True)

        m.d.d32h += d32h.eq(self.d)

        # Latch a, d, we in a2, d2, we2 on port2_latch
        _ama.ClockDomain("port2", reset_less=True)

        a2 = _ama.Signal(9, reset_less=True)
        d2 = _ama.Signal(32, reset_less=True)
        we2 = _ama.Signal(4, reset_less=True)

        m.d.port2 += (
            a2.eq(self.a),
            d2.eq(_ama.Cat(self.d, d32h)),
            we2.eq(self.we),
        )

        # Connect inputs of the SRAM blocks
        m.d.comb += (
            sp1.a.eq(self.a[:7]),
            sp1.d.eq(self.d[:8]),
            sp1.we.eq(self.we[0]),
            sp1.clk.eq(self.clk1),

            sp2.a.eq(self.a[:8]),
            sp2.d.eq(self.d),
            sp2.we.eq(self.we[:2]),
            sp2.clk.eq(self.clk1),

            sp3.a.eq(self.a),
            sp3.d.eq(_ama.Cat(self.d, d32h)),
            sp3.we.eq(self.we),
            sp3.clk.eq(self.clk1),

            dp1.a1.eq(self.a[:7]),
            dp1.d1.eq(self.d[:8]),
            dp1.we1.eq(self.we[0]),
            dp1.clk1.eq(self.clk1),
            dp1.a2.eq(a2[:7]),
            dp1.d2.eq(d2[:8]),
            dp1.we2.eq(we2[0]),
            dp1.clk2.eq(self.clk2),

            dp2.a1.eq(self.a[:8]),
            dp2.d1.eq(self.d),
            dp2.we1.eq(self.we[:2]),
            dp2.clk1.eq(self.clk1),
            dp2.a2.eq(a2[:8]),
            dp2.d2.eq(d2[:16]),
            dp2.we2.eq(we2[:2]),
            dp2.clk2.eq(self.clk2),

            dp3.a1.eq(self.a),
            dp3.d1.eq(_ama.Cat(self.d, d32h)),
            dp3.we1.eq(self.we),
            dp3.clk1.eq(self.clk1),
            dp3.a2.eq(a2),
            dp3.d2.eq(d2),
            dp3.we2.eq(we2),
            dp3.clk2.eq(self.clk2),
        )

        # Connect outputs of the SRAMs
        q_array = _ama.Array((
            sp1.q,
            sp2.q[:8],
            sp2.q[8:],
            sp3.q[:8],
            sp3.q[8:16],
            sp3.q[16:24],
            sp3.q[24:],

            dp1.q1,
            dp2.q1[:8],
            dp2.q1[8:],
            dp3.q1[:8],
            dp3.q1[8:16],
            dp3.q1[16:24],
            dp3.q1[24:],

            dp1.q2,
            dp2.q2[:8],
            dp2.q2[8:],
            dp3.q2[:8],
            dp3.q2[8:16],
            dp3.q2[16:24],
            dp3.q2[24:],
        ))
        m.d.comb += self.q.eq(q_array[self.q_idx])

        return m


for variant in ("", "R", "5V"):
    top = TestChip(variant=variant)
    with open(f"verilog/TestChip{variant}.v", "w") as f:
        f.write(verilog.convert(
            top, "TestChip", ports=(
                top.a, top.d, top.we,
                top.q, top.q_idx,
                top.clk1, top.clk2,
            ), emit_src=False, strip_internal_attrs=True,
        ))
