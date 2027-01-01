# CoOrb: the smallest FU. A faint, see-through light that floats above other windows and is easy to ignore.
#   One press: the ember rises, and you can talk. Drag it anywhere, and it stays there. Right button: its few choices.
#   Orange and slow: well. Blue and very slow: resting. A bright ring: an answer is waiting. Red: FU needs a look. Grey: it can't see FU.
# It never takes the keyboard, makes no sound, and leaves the screen when something fills it (a film, a game, a talk).
#   orb.ps1 -Shot <folder>    draws a few pictures of itself and leaves, for checking
param([string]$Shot)
if (-not ('Orb' -as [type])) {
$src = @'
using System; using System.Collections.Generic; using System.Drawing; using System.Drawing.Imaging; using System.IO; using System.Net.Http; using System.Runtime.InteropServices; using System.Text.Json; using System.Threading.Tasks; using System.Windows.Forms;
public class Orb : Form {
  [StructLayout(LayoutKind.Sequential)] struct P { public int x, y; } [StructLayout(LayoutKind.Sequential)] struct Z { public int w, h; } [StructLayout(LayoutKind.Sequential, Pack = 1)] struct B { public byte op, fl, al, fm; }
  [DllImport("user32.dll")] static extern bool UpdateLayeredWindow(IntPtr h, IntPtr d, ref P at, ref Z size, IntPtr s, ref P from, int key, ref B b, int f);
  [DllImport("user32.dll")] static extern IntPtr GetDC(IntPtr h); [DllImport("user32.dll")] static extern int ReleaseDC(IntPtr h, IntPtr d); [DllImport("gdi32.dll")] static extern IntPtr CreateCompatibleDC(IntPtr d); [DllImport("gdi32.dll")] static extern bool DeleteDC(IntPtr d); [DllImport("gdi32.dll")] static extern IntPtr SelectObject(IntPtr d, IntPtr o); [DllImport("gdi32.dll")] static extern bool DeleteObject(IntPtr o);
  [DllImport("shell32.dll")] static extern int SHQueryUserNotificationState(out int s); [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int w, int t, uint f);
  const string U = "http://127.0.0.1:8765"; static readonly HttpClient H = new HttpClient { Timeout = TimeSpan.FromSeconds(8) };
  public Action Touch = () => { }, OpenWall = () => { }, OpenFU = () => { }; public Action<string> Say = s => { }; public string Home = "";
  public bool Waiting; public string Line = "FU"; string health = "UNKNOWN"; bool resting, seen, on = true; double since; int size = 1, faint = 1; float k = 1; double t, show = .4, ring; bool over, down, moved; Point grab, from; Point? home; Timer tick; Task<string> ask; DateTime asked = DateTime.MinValue, faded = DateTime.MinValue; ToolTip tip = new ToolTip { InitialDelay = 250, ShowAlways = true }; readonly ContextMenuStrip menu = new ContextMenuStrip { Font = new Font("Segoe UI", 11) };
  static readonly double[] Faint = { .24, .42, .75 }; static readonly int[] Sizes = { 44, 64, 96 };
  int D => (int)Math.Round(Sizes[size] * k); string Mem => Path.Combine(Home, "orb.json");
  public Orb() {
    FormBorderStyle = FormBorderStyle.None; ShowInTaskbar = false; TopMost = true; StartPosition = FormStartPosition.Manual; Text = "FU's orb"; AccessibleName = "FU's orb. Press to talk with FU."; k = DeviceDpi / 96f; Cursor = Cursors.Hand; since = Now();
    void Item(string s, Action a) { var i = menu.Items.Add(s); i.Click += (o, e) => a(); }
    Item("Talk with FU", () => Touch()); Item("Open the CoWall", () => { See(); OpenWall(); }); Item("What FU is doing", () => OpenFU()); menu.Items.Add("-");
    Item("Fainter", () => { faint = Math.Max(0, faint - 1); Keep(); }); Item("Brighter", () => { faint = Math.Min(2, faint + 1); Keep(); }); Item("Smaller", () => Grow(-1)); Item("Bigger", () => Grow(1)); menu.Items.Add("-");
    Item("Hide the orb", () => { Set(false); Say("The orb is hidden. To bring it back, touch FU's small light by the clock and say: show orb"); });
    tick = new Timer { Interval = 90 }; tick.Tick += (o, e) => Step();
  }
  static double Now() => DateTimeOffset.UtcNow.ToUnixTimeMilliseconds() / 1000.0;
  protected override bool ShowWithoutActivation => true;
  protected override CreateParams CreateParams { get { var c = base.CreateParams; c.ExStyle |= 0x80000 | 0x80 | 0x08000000 | 0x8; return c; } }
  void Grow(int d) { var c = new Point(Left + D / 2, Top + D / 2); size = Math.Clamp(size + d, 0, 2); Location = Fit(new Point(c.X - D / 2, c.Y - D / 2)); Keep(); Draw(); }
  Point Fit(Point p) { var w = Screen.FromPoint(new Point(p.X + D / 2, p.Y + D / 2)).WorkingArea; return new Point(Math.Clamp(p.X, w.Left, Math.Max(w.Left, w.Right - D)), Math.Clamp(p.Y, w.Top, Math.Max(w.Top, w.Bottom - D))); }
  public void Begin() { var w = Screen.PrimaryScreen.WorkingArea; var p = new Point(w.Right - D - (int)(24 * k), w.Bottom - D - (int)(24 * k));
    try { using var j = JsonDocument.Parse(File.ReadAllText(Mem)); var r = j.RootElement; on = r.GetProperty("on").GetBoolean(); size = Math.Clamp(r.GetProperty("size").GetInt32(), 0, 2); faint = Math.Clamp(r.GetProperty("faint").GetInt32(), 0, 2); p = new Point(r.GetProperty("x").GetInt32(), r.GetProperty("y").GetInt32()); } catch { }
    Location = Fit(p); if (on) { Show(); Draw(); } tick.Start(); }
  void Keep() { try { File.WriteAllText(Mem, JsonSerializer.Serialize(new Dictionary<string, object> { ["on"] = on, ["size"] = size, ["faint"] = faint, ["x"] = (home ?? Location).X, ["y"] = (home ?? Location).Y })); } catch { } }
  public void Set(bool v) { on = v; if (v) { Location = Fit(Location); Show(); Draw(); } else Hide(); Keep(); }
  void See() { since = Now(); Waiting = false; }
  protected override void OnMouseEnter(EventArgs e) { over = true; base.OnMouseEnter(e); tip.SetToolTip(this, Line); }
  protected override void OnMouseLeave(EventArgs e) { over = false; base.OnMouseLeave(e); }
  protected override void OnMouseDown(MouseEventArgs e) { if (e.Button == MouseButtons.Left) { down = true; moved = false; grab = Cursor.Position; from = Location; } }
  protected override void OnMouseMove(MouseEventArgs e) { if (!down) return; var c = Cursor.Position; if (!moved && Math.Abs(c.X - grab.X) + Math.Abs(c.Y - grab.Y) < 6 * k) return; moved = true; Location = new Point(from.X + c.X - grab.X, from.Y + c.Y - grab.Y); Draw(); }
  protected override void OnMouseUp(MouseEventArgs e) { if (e.Button == MouseButtons.Right) { menu.Show(Cursor.Position); return; } if (!down) return; down = false; if (moved) { home = null; Location = Fit(Location); Keep(); Draw(); } else { See(); Touch(); } }
  // When FU's own panel opens over the orb's place, the orb waits beside it, so that it never sits on a word. Then it goes home.
  void Aside() { if (down) return; var mine = new Rectangle(home ?? Location, new Size(D, D)); var other = Rectangle.Empty; foreach (Form f in Application.OpenForms) if (f != this && f.Visible && f.Bounds.IntersectsWith(mine)) other = f.Bounds;
    Point to; if (other.IsEmpty) { if (home == null) return; to = home.Value; home = null; } else { int gap = (int)(10 * k); var w = Screen.FromRectangle(other).WorkingArea; to = other.Left - D - gap >= w.Left ? new Point(other.Left - D - gap, mine.Y) : Fit(new Point(mine.X, other.Top - D - gap)); home = mine.Location; }
    if (to != Location) { Location = to; show = 0; } }
  void Step() {
    Aside();
    if (ask != null && ask.IsCompleted) { if (ask.Status == TaskStatus.RanToCompletion) { try { Read(ask.Result); seen = true; } catch { seen = false; } } else seen = false; if (!seen) Line = "I can't see FU just now. Its keeper looks again within a quarter of an hour."; ask = null; }
    if (ask == null && (DateTime.Now - asked).TotalSeconds > 4) { asked = DateTime.Now; try { ask = H.GetStringAsync(U + "/state"); } catch { } }
    if ((DateTime.Now - faded).TotalSeconds > 2) { faded = DateTime.Now; int s; bool full = SHQueryUserNotificationState(out s) == 0 && (s == 2 || s == 3 || s == 4); if (on && Visible == full) { if (full) Hide(); else Show(); } if (on && !full) SetWindowPos(Handle, (IntPtr)(-1), 0, 0, 0, 0, 0x13); }
    if (!on || !Visible) return; bool still = !SystemInformation.UIEffectsEnabled; double want = over || down ? 1 : Waiting ? .92 : health == "RED" ? .9 : Faint[faint]; show += (want - show) * .16; ring += ((Waiting ? 1 : 0) - ring) * .12; t += still ? 0 : tick.Interval / 1000.0 * (resting ? .45 : 1); Draw();
  }
  void Read(string j) { using var d = JsonDocument.Parse(j); var r = d.RootElement; var m = r.GetProperty("mood"); health = m.GetProperty("health").GetString(); resting = m.GetProperty("resting").GetBoolean(); int left = 0; if (r.TryGetProperty("fu", out var f) && f.ValueKind == JsonValueKind.Object) left = f.GetProperty("left").GetInt32();
    bool w = false; foreach (var x in r.GetProperty("marks").EnumerateArray()) { bool first = x.TryGetProperty("first", out var g) && g.ValueKind == JsonValueKind.True; if ((first || x.GetProperty("who").GetString() == "bigger") && x.GetProperty("t").GetDouble() > since) w = true; } Waiting = w;
    Line = w ? "FU answered you. Press to talk, or open the CoWall to read it." : health == "RED" ? "FU needs a look." : resting ? "FU is resting." : left > 0 ? $"FU is well, with {left:N0} small jobs to go." : "FU is well."; if (over) tip.SetToolTip(this, Line); }
  static double Hs(int x, int y, int z) { unchecked { uint h = (uint)(x * 374761393 + y * 668265263 + z * 2147483647 ^ 0x5bd1e995); h = (h ^ (h >> 13)) * 1274126177u; return ((h ^ (h >> 16)) & 0xffff) / 65535.0; } }
  static double N(double x, double y, double z) { int a = (int)Math.Floor(x), b = (int)Math.Floor(y), c = (int)Math.Floor(z); double u = x - a, v = y - b, w = z - c; u *= u * (3 - 2 * u); v *= v * (3 - 2 * v); w *= w * (3 - 2 * w); double L(double p, double q, double f) => p + (q - p) * f;
    return L(L(L(Hs(a, b, c), Hs(a + 1, b, c), u), L(Hs(a, b + 1, c), Hs(a + 1, b + 1, c), u), v), L(L(Hs(a, b, c + 1), Hs(a + 1, b, c + 1), u), L(Hs(a, b + 1, c + 1), Hs(a + 1, b + 1, c + 1), u), v), w); }
  static double M(double x, double y, double z) => .6 * N(x, y, z) + .28 * N(2.1 * x + 5, 2.1 * y, 2.1 * z) + .12 * N(4.3 * x, 4.3 * y + 9, 4.3 * z);
  // a ball of cloud, turning. Its light is even at the heart, so that no hollow can look like an eye
  Bitmap Make(int n, double sh) {
    double[] c = !seen ? new[] { 150.0, 160, 172 } : health == "RED" ? new[] { 255.0, 92, 84 } : resting ? new[] { 150.0, 164, 236 } : new[] { 255.0, 166, 82 }; double beat = Math.Exp(-Math.Pow((t / (resting ? 9 : 5.2) % 1 - .15) / .09, 2)), R = .50 + .012 * beat, a = t * .22, ca = Math.Cos(a), sa = Math.Sin(a), q = t * .05; var px = new int[n * n];
    for (int y = 0; y < n; y++) for (int x = 0; x < n; x++) { double X = (x + .5) / n * 2 - 1, Y = (y + .5) / n * 2 - 1, r = Math.Sqrt(X * X + Y * Y); if (r > 1) continue; double al, li;
      if (r < R) { double z = Math.Sqrt(R * R - r * r) / R, nx = X / R, ny = Y / R, m = M(1.9 * (nx * ca + z * sa) + 3, 1.9 * ny + q, 1.9 * (z * ca - nx * sa) + 7), e = 1 - z, lit = .5 + .5 * (-.45 * nx - .6 * ny + .66 * z); m = Math.Clamp((m - .28) * 2.1, 0, 1); al = .26 + .36 * m + .30 * e * e * e + .10 * beat; li = .52 + .62 * m * (.4 + .8 * lit) + .30 * lit + .16 * e * e * e + .14 * beat; }
      else { double g = (r - R) / (1 - R), w = M(2.3 * X + 11, 2.3 * Y - q * 3, 1.5 * q + 2); al = Math.Pow(1 - g, 2.6) * (.10 + .62 * w * w + .10 * beat); li = .75 + .3 * w; }
      double edge = Math.Exp(-Math.Pow((r - R) / .05, 2)), rg = ring * Math.Exp(-Math.Pow((r - (R + .15 + .03 * Math.Sin(t * 2.4))) / .028, 2)); al = Math.Min(1, al + .16 * edge + .85 * rg); double l1 = Math.Min(1, li), wh = Math.Min(1, .45 * Math.Max(0, li - 1) + .7 * rg); al *= sh;
      int C(double v) => (int)Math.Clamp((v * l1 + (255 - v * l1) * wh) * al, 0, 255 * al); px[y * n + x] = (int)Math.Round(255 * al) << 24 | C(c[0]) << 16 | C(c[1]) << 8 | C(c[2]); }
    var o = new Bitmap(n, n, PixelFormat.Format32bppPArgb); var d = o.LockBits(new Rectangle(0, 0, n, n), ImageLockMode.WriteOnly, PixelFormat.Format32bppPArgb); Marshal.Copy(px, 0, d.Scan0, px.Length); o.UnlockBits(d); return o; }
  void Draw() { if (!IsHandleCreated || !Visible) return; int n = D; using var b = Make(n, show); IntPtr s = GetDC(IntPtr.Zero), m = CreateCompatibleDC(s), h = b.GetHbitmap(Color.FromArgb(0)), old = SelectObject(m, h); try { var at = new P { x = Left, y = Top }; var z = new Z { w = n, h = n }; var f = new P(); var bl = new B { al = 255, fm = 1 }; UpdateLayeredWindow(Handle, s, ref at, ref z, m, ref f, 0, ref bl, 2); } finally { SelectObject(m, old); DeleteObject(h); DeleteDC(m); ReleaseDC(IntPtr.Zero, s); } }
  public string Picture(string file) { int n = 192, i = 0; using var all = new Bitmap(6 * 220, 2 * 220); using var g = Graphics.FromImage(all); var w = System.Diagnostics.Stopwatch.StartNew();
    foreach (var dark in new[] { true, false }) { g.FillRectangle(dark ? Brushes.Black : Brushes.WhiteSmoke, 0, dark ? 0 : 220, 6 * 220, 220); i = 0; foreach (var s in new (string, bool, bool, double, double, double)[] { ("GREEN", false, true, .42, 0, 3), ("GREEN", false, true, 1, 0, 9), ("GREEN", false, true, .92, 1, 14), ("GREEN", true, true, .42, 0, 5), ("RED", false, true, .9, 0, 2), ("GREEN", false, false, .42, 0, 7) }) { health = s.Item1; resting = s.Item2; seen = s.Item3; ring = s.Item5; t = s.Item6; using var b = Make(n, s.Item4); g.DrawImage(b, 14 + 220 * i++, dark ? 14 : 234); } }
    long ms = w.ElapsedMilliseconds / 12; all.Save(file); w.Restart(); for (int q = 0; q < 20; q++) using (Make(D, 1)) t += .09; return $"each big picture {ms} ms; at its real size, {D} pixels, {w.ElapsedMilliseconds / 20.0:0.0} ms"; }
}
'@
$wf = Split-Path ([Windows.Forms.Form].Assembly.Location)
$refs = @(Get-ChildItem "$PSHOME\ref\*.dll" -EA SilentlyContinue | % FullName); $refs += 'System.Windows.Forms','System.Drawing.Common','System.Windows.Forms.Primitives','System.Private.Windows.Core','System.Private.Windows.GdiPlus' | % { "$wf\$_.dll" } | ? { Test-Path $_ }
Add-Type -TypeDefinition $src -ReferencedAssemblies $refs -IgnoreWarnings
}
if ($Shot) { $o = [Orb]::new(); $o.Picture("$Shot\orb.png"); exit }
