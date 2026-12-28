from pathlib import Path

root = Path("psykhushka")

def replace_file(rel, old, new):
    path = root / rel
    source = path.read_text(encoding="utf-8")
    if old not in source:
        if new in source:
            return
        raise SystemExit(f"Expected code fragment not found in {path}: {old[:80]!r}")
    path.write_text(source.replace(old, new), encoding="utf-8")

replace_file("autoload/Sfx.gd", "\tvar pan := randf_range(-0.9, 0.9)\n", "")
replace_file(
    "autoload/Sfx.gd",
    "\tvar st := StereoPanner.new()\n\tst.pan = pan\n\tadd_child(p)\n\tadd_child(st)\n\tp.finished.connect(_free2.bind(p, st))\n",
    "\tadd_child(p)\n\tp.finished.connect(p.queue_free)\n"
)
replace_file(
    "autoload/Sfx.gd",
    "func _free2(a: Node, b: Node) -> void:\n\ta.queue_free()\n\tb.queue_free()\n\n",
    ""
)
replace_file(
    "autoload/Sfx.gd",
    "\t\tvar env := (1.0 - k) * minf(t * 60.0, 1.0)",
    "\t\tvar env: float = (1.0 - k) * minf(t * 60.0, 1.0)"
)
replace_file("scripts/HUD.gd", "\t_process_mode = Node.PROCESS_MODE_ALWAYS", "\tprocess_mode = Node.PROCESS_MODE_ALWAYS")
replace_file("scripts/Level.gd", "\tif _fake_wall.visible:\n\n\t# «Дыхание» стен", "\t# «Дыхание» стен")

preset = root / "export_presets.cfg"
preset_text = preset.read_text(encoding="utf-8").replace('gradle_build/target_sdk="35"', 'gradle_build/target_sdk="33"')
preset.write_text(preset_text, encoding="utf-8")
print("Applied Godot 4.3 compatibility fixes.")
