import base64
import os

def get_b64(path):
    if not os.path.exists(path):
        return ""
    with open(path, 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode('utf-8')

icon_dark = get_b64('icons/res/drawable-xxhdpi/icon_folder.png')
icon_light = get_b64('icons/res/drawable-xxhdpi/icon_folder_light.png')
grid_four_dark = get_b64('icons/res/drawable-xxhdpi/folder_bg_grid_four_reserved.png')
grid_four_light = get_b64('icons/res/drawable-xxhdpi/folder_bg_grid_four_light_reserved.png')
open_bg = get_b64('launcher/res/drawable-xxhdpi/folder_background.png')

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dark HOS3 - OnePlus Nord Edition | HyperOS Theme</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .glow-nord {{
            box-shadow: 0 0 35px rgba(0, 229, 255, 0.4);
        }}
        .glass-panel {{
            background: rgba(22, 27, 34, 0.85);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(0, 229, 255, 0.2);
        }}
    </style>
</head>
<body class="bg-[#0b0f14] text-gray-200 min-h-screen p-4 sm:p-8 font-sans antialiased selection:bg-cyan-500 selection:text-black">
    <div class="max-w-4xl mx-auto space-y-8">
        
        <!-- Hero Header -->
        <header class="glass-panel rounded-2xl p-6 sm:p-8 border border-cyan-500/30 relative overflow-hidden">
            <div class="absolute -top-24 -right-24 w-72 h-72 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
            <div class="flex flex-wrap items-center justify-between gap-4">
                <div class="space-y-2">
                    <div class="flex items-center space-x-3">
                        <span class="px-3 py-1 text-xs font-bold uppercase tracking-wider rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">OnePlus Nord Edition</span>
                        <span class="text-xs text-gray-400">HyperOS &bull; MIUI 14+</span>
                    </div>
                    <h1 class="text-3xl sm:text-4xl font-extrabold text-white tracking-tight flex items-center gap-2">
                        <span class="text-cyan-400">✦</span> Dark HOS3
                    </h1>
                    <p class="text-sm text-gray-300 max-w-xl">
                        A reverse-engineered, high-performance Xiaomi HyperOS theme reimagined with the iconic <strong>OnePlus Nord Series</strong> design system — featuring Nord Cyan (<code class="text-cyan-300">#00E5FF</code>), frosted obsidian glass, and continuous squircle curvature.
                    </p>
                </div>

                <!-- Download Action Button -->
                <div class="flex flex-col sm:items-end gap-2">
                    <a href="Dark_HOS3_Nord_Edition.mtz" download class="inline-flex items-center justify-center gap-2 bg-gradient-to-r from-cyan-500 to-teal-400 hover:from-cyan-400 hover:to-teal-300 text-slate-950 font-bold px-6 py-3 rounded-xl shadow-lg shadow-cyan-500/25 transition-all transform hover:-translate-y-0.5 active:translate-y-0 text-sm">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
                        Download .MTZ Theme
                    </a>
                    <span class="text-[11px] text-gray-400">v1.0 &bull; Ready for Theme Tester &bull; 47 MB</span>
                </div>
            </div>
        </header>

        <!-- Nord Color System Palette -->
        <section class="grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs">
            <div class="p-4 rounded-xl glass-panel flex flex-col items-center text-center">
                <div class="w-8 h-8 rounded-full bg-[#00e5ff] shadow-[0_0_14px_#00e5ff] mb-2.5"></div>
                <span class="font-mono font-bold text-white">#00E5FF</span>
                <span class="text-gray-400 mt-0.5">Nord Cyan Glow</span>
            </div>
            <div class="p-4 rounded-xl glass-panel flex flex-col items-center text-center">
                <div class="w-8 h-8 rounded-full bg-[#00bac7] shadow-[0_0_14px_#00bac7] mb-2.5"></div>
                <span class="font-mono font-bold text-white">#00BAC7</span>
                <span class="text-gray-400 mt-0.5">Nord Signature Teal</span>
            </div>
            <div class="p-4 rounded-xl glass-panel flex flex-col items-center text-center">
                <div class="w-8 h-8 rounded-full bg-[#0f151c] border border-gray-600 mb-2.5"></div>
                <span class="font-mono font-bold text-white">#0F151C (75%)</span>
                <span class="text-gray-400 mt-0.5">Obsidian Dark Glass</span>
            </div>
            <div class="p-4 rounded-xl glass-panel flex flex-col items-center text-center">
                <div class="w-8 h-8 rounded-full bg-[#eef7fa] border border-cyan-300 mb-2.5"></div>
                <span class="font-mono font-bold text-white">#EEF7FA (70%)</span>
                <span class="text-gray-400 mt-0.5">Aquamorphic Light</span>
            </div>
        </section>

        <!-- Showcase Cards -->
        <section class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <!-- Standard Folder Icon -->
            <div class="glass-panel rounded-2xl p-5 flex flex-col items-center text-center">
                <h3 class="text-sm font-semibold text-white mb-1">Homescreen Folder Icon</h3>
                <p class="text-xs text-gray-400 mb-4">257×256 Squircle with Nord Glow</p>
                <div class="relative p-6 rounded-2xl bg-gradient-to-b from-[#182029] to-[#0f141a] border border-gray-800 flex items-center justify-center min-h-[160px] w-full">
                    <img src="{icon_dark}" class="w-24 h-24 object-contain transition-transform hover:scale-110 drop-shadow-[0_10px_20px_rgba(0,0,0,0.5)]" alt="Nord Dark Folder Icon">
                </div>
                <div class="mt-4 text-left w-full space-y-1.5 text-xs text-gray-300">
                    <div>• <strong class="text-white">Shape:</strong> OxygenOS Continuous Squircle</div>
                    <div>• <strong class="text-white">Rim:</strong> Glowing #00E5FF 1.75px contour</div>
                    <div>• <strong class="text-white">Fill:</strong> Frosted translucent obsidian</div>
                </div>
            </div>

            <!-- Enlarged Big Folder -->
            <div class="glass-panel rounded-2xl p-5 flex flex-col items-center text-center">
                <h3 class="text-sm font-semibold text-white mb-1">2×2 Enlarged Folder</h3>
                <p class="text-xs text-gray-400 mb-4">440×440 OxygenOS Card</p>
                <div class="relative p-4 rounded-2xl bg-gradient-to-b from-[#182029] to-[#0f141a] border border-gray-800 flex items-center justify-center min-h-[160px] w-full">
                    <img src="{grid_four_dark}" class="w-28 h-28 object-contain transition-transform hover:scale-110 drop-shadow-[0_10px_20px_rgba(0,0,0,0.5)]" alt="Enlarged Folder Dark">
                </div>
                <div class="mt-4 text-left w-full space-y-1.5 text-xs text-gray-300">
                    <div>• <strong class="text-white">Grid:</strong> 440×440 Big Folder plate</div>
                    <div>• <strong class="text-white">Aura:</strong> Top-down ambient cyan wash</div>
                    <div>• <strong class="text-white">Corners:</strong> Smooth ~96px continuous radius</div>
                </div>
            </div>

            <!-- Opened Folder Window -->
            <div class="glass-panel rounded-2xl p-5 flex flex-col items-center text-center">
                <h3 class="text-sm font-semibold text-white mb-1">Opened Folder Window</h3>
                <p class="text-xs text-gray-400 mb-4">396×646 Expanded Modal</p>
                <div class="relative p-3 rounded-2xl bg-gradient-to-b from-[#182029] to-[#0f141a] border border-gray-800 flex items-center justify-center min-h-[160px] w-full">
                    <img src="{open_bg}" class="h-36 object-contain transition-transform hover:scale-105 drop-shadow-[0_10px_20px_rgba(0,0,0,0.5)]" alt="Nord Open Folder Background">
                </div>
                <div class="mt-4 text-left w-full space-y-1.5 text-xs text-gray-300">
                    <div>• <strong class="text-white">Header:</strong> Nord Cyan gradient banner</div>
                    <div>• <strong class="text-white">Fill:</strong> Deep #0E1219 at 88% alpha</div>
                    <div>• <strong class="text-white">Frame:</strong> High-res stretchable container</div>
                </div>
            </div>
        </section>

        <!-- Light Mode Variations -->
        <section class="glass-panel rounded-2xl p-6">
            <h3 class="text-sm font-semibold text-white mb-4 flex items-center gap-2">
                <span class="text-cyan-400">☼</span> Light Mode Aquamorphic Variants
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div class="p-4 rounded-xl bg-[#10151c]/70 border border-gray-800/80 flex items-center space-x-4">
                    <img src="{icon_light}" class="w-16 h-16 object-contain" alt="Nord Light Icon">
                    <div class="text-xs space-y-1">
                        <div class="font-semibold text-white">icon_folder_light.png</div>
                        <div class="text-gray-400">Crystalline translucent body with #00BAC7 Nord Teal border stroke.</div>
                    </div>
                </div>
                <div class="p-4 rounded-xl bg-[#10151c]/70 border border-gray-800/80 flex items-center space-x-4">
                    <img src="{grid_four_light}" class="w-16 h-16 object-contain" alt="Nord Light Enlarged Folder">
                    <div class="text-xs space-y-1">
                        <div class="font-semibold text-white">folder_bg_grid_four_light_reserved.png</div>
                        <div class="text-gray-400">Crisp frosted glass 2×2 card with top specular reflection line.</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- How to Install Instructions -->
        <section class="glass-panel rounded-2xl p-6 space-y-4">
            <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="text-cyan-400">⚡</span> Quick Installation Guide (Xiaomi / Redmi / POCO)
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs text-gray-300">
                <div class="p-4 rounded-xl bg-gray-900/60 border border-gray-800 space-y-2">
                    <div class="font-bold text-cyan-400 text-sm">Step 1</div>
                    <p>Download <strong class="text-white">Dark_HOS3_Nord_Edition.mtz</strong> to your phone's Internal Storage.</p>
                </div>
                <div class="p-4 rounded-xl bg-gray-900/60 border border-gray-800 space-y-2">
                    <div class="font-bold text-cyan-400 text-sm">Step 2</div>
                    <p>Open <strong class="text-white">Theme Tester for MIUI</strong> or <strong class="text-white">MIUI Theme Editor</strong> from Google Play, tap Browse, and select the file.</p>
                </div>
                <div class="p-4 rounded-xl bg-gray-900/60 border border-gray-800 space-y-2">
                    <div class="font-bold text-cyan-400 text-sm">Step 3</div>
                    <p>Tap <strong class="text-white">Install</strong>, then open the stock <strong class="text-white">Themes app &gt; Profile &gt; Themes</strong> and tap Apply.</p>
                </div>
            </div>
        </section>

        <!-- Footer -->
        <footer class="text-center text-xs text-gray-400 py-4 border-t border-gray-800/60">
            <p>GitHub Repository: <a href="https://github.com/tejasbargat16-ux/new_reverse_enginnering_theme" class="text-cyan-400 hover:underline">tejasbargat16-ux/new_reverse_enginnering_theme</a></p>
        </footer>

    </div>
</body>
</html>
"""

# 1. Save to index.html in the repo root for GitHub Pages
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("Saved public index.html successfully!")

# 2. Also keep artifact copy
target_dir = r"C:\Users\tejas\.gemini\antigravity\brain\c9bdfec2-462c-47d2-ab8d-999e335d4174"
if os.path.exists(target_dir):
    with open(os.path.join(target_dir, "nord_folder_showcase.html"), "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Saved brain artifact showcase copy.")
