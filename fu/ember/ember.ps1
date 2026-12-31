# FU's ember, grown up. Touch the small one in the corner and this one rises: say something, and it answers. No menu.
# Still, it is a crystal, so that anybody can see at once that this is something else. Spoken to, it melts and lives (CoCrystalMorph).
# Whoever would rather have the old menu only has to say so: "old menu". A line in that menu brings this back.
#   ember.ps1 -Shot <folder>    draws a few pictures of itself and leaves, for checking
# Your words go on the wall, where they stay on this PC. The answer is the wall's answer.
param([string]$Shot)
if (-not ('Ember' -as [type])) {
$src = @'
using System; using System.Collections.Generic; using System.Drawing; using System.Drawing.Drawing2D; using System.Drawing.Text; using System.Linq; using System.Net.Http; using System.Runtime.InteropServices; using System.Text; using System.Text.Json; using System.Threading.Tasks; using System.Windows.Forms;
public class Ember : Form {
  [DllImport("dwmapi.dll")] static extern int DwmSetWindowAttribute(IntPtr h, int a, ref int v, int n);
  const string U = "http://127.0.0.1:8765"; static readonly HttpClient H = Make(); static HttpClient Make() { var h = new HttpClient { Timeout = TimeSpan.FromSeconds(12) }; h.DefaultRequestHeaders.Add("Origin", U); return h; }
  static readonly Color Rock = Color.FromArgb(29, 23, 20), Bone = Color.FromArgb(243, 230, 211), Dim = Color.FromArgb(176, 154, 134);
  public Action OpenWall = () => { }, OpenFU = () => { }, OpenMap = () => { }; public string Home = ""; bool first; string pref => System.IO.Path.Combine(Home, "ember_choice.txt"); string began => System.IO.Path.Combine(Home, "ember_first_seen.txt");
  public bool Old { get { try { return Home != "" && System.IO.File.ReadAllText(pref).Trim() == "old"; } catch { return false; } } }
  bool FirstDay() { try { if (Home == "") return true; if (!System.IO.File.Exists(began)) System.IO.File.WriteAllText(began, DateTime.Now.ToString("s")); return DateTime.Now < DateTime.Parse(System.IO.File.ReadAllText(began)).AddHours(24); } catch { return false; } }
  TextBox box; Label hint; Timer t; Task<string> state; Task<HttpResponseMessage> sent; float k; double cry = 1, a, energy = .4, kick, fade = 1, rise; string id = "", words = "", status = "", note = "", health = "GREEN"; bool resting, thinking, down; DateTime gone = DateTime.MinValue, asked, looked = DateTime.MinValue, warmed = DateTime.MinValue; List<LinkLabel> links = new List<LinkLabel>();
  public Ember() {
    k = DeviceDpi / 96f; FormBorderStyle = FormBorderStyle.None; ShowInTaskbar = false; TopMost = true; StartPosition = FormStartPosition.Manual; DoubleBuffered = true; BackColor = Rock; ClientSize = new Size(S(390), S(520)); Text = "FU"; KeyPreview = true; AccessibleName = "FU. Say something, and press Enter.";
    box = new TextBox { BorderStyle = BorderStyle.None, BackColor = Rock, ForeColor = Bone, Font = new Font("Candara", 15), Multiline = true, Location = new Point(S(30), S(398)), Size = new Size(S(330), S(58)), AccessibleName = "Say something to FU" }; Controls.Add(box);
    hint = new Label { Text = "Say something", ForeColor = Dim, BackColor = Rock, Font = box.Font, AutoSize = true, Location = new Point(0, 0), Cursor = Cursors.IBeam }; hint.Click += (o, e) => box.Focus(); box.Controls.Add(hint);
    Link("The wall", 30, () => OpenWall()); Link("What FU is doing", 108, () => OpenFU()); Link("Fly through it all", 238, () => OpenMap());
    box.TextChanged += (o, e) => { hint.Visible = box.Text.Length == 0; kick = Math.Min(1.4, kick + .35); Warm(); };
    box.KeyDown += (o, e) => { if (e.KeyCode == Keys.Enter && !e.Shift) { e.SuppressKeyPress = true; Say(); } };
    KeyDown += (o, e) => { if (e.KeyCode == Keys.Escape) Hide(); }; Deactivate += (o, e) => Hide();
    t = new Timer { Interval = 33 }; t.Tick += (o, e) => Step(); VisibleChanged += (o, e) => { t.Enabled = Visible; if (Visible) { rise = 0; looked = DateTime.MinValue; } else gone = DateTime.Now; };
  }
  int S(double v) => (int)Math.Round(v * k);
  void Link(string s, int x, Action go) { var l = new LinkLabel { Text = s, AutoSize = true, Location = new Point(S(x), S(478)), Font = new Font("Candara", 11), LinkColor = Dim, ActiveLinkColor = Bone, BackColor = Rock, LinkBehavior = LinkBehavior.HoverUnderline }; l.LinkClicked += (o, e) => { Hide(); go(); }; Controls.Add(l); links.Add(l); }
  protected override CreateParams CreateParams { get { var c = base.CreateParams; c.ClassStyle |= 0x20000; c.ExStyle |= 0x80; return c; } }
  protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); int v = 2; try { DwmSetWindowAttribute(Handle, 33, ref v, 4); } catch { } }
  public void Rise() { if (Visible) { Hide(); return; } if ((DateTime.Now - gone).TotalMilliseconds < 350) return; var w = Screen.FromPoint(Cursor.Position).WorkingArea; Location = new Point(Math.Min(w.Right - Width - S(12), Math.Max(w.Left + S(12), Cursor.Position.X - Width / 2)), w.Bottom - Height - S(12)); Show(); Activate(); box.Focus(); first = FirstDay(); Warm(); }
  void Warm() { if ((DateTime.Now - warmed).TotalSeconds > 20) { warmed = DateTime.Now; Post("/here", "{}"); } }
  Task<HttpResponseMessage> Post(string p, string b) { try { return H.PostAsync(U + p, new StringContent(b, Encoding.UTF8, "application/json")); } catch { return null; } }
  void Say() { var s = box.Text.Trim(); if (s.Length == 0) return; var w = s.ToLower().Trim('.', '!', '?');
    if (s.Length < 60 && System.Text.RegularExpressions.Regex.IsMatch(w, @"\b(old|legacy|normal|classic) menu\b")) { try { System.IO.File.WriteAllText(pref, "old"); } catch { } box.Clear(); words = "Done. Next time you touch me you get the old menu. It has a line at the top that brings me back."; fade = 0; return; }
    id = Guid.NewGuid().ToString().Substring(0, 18); sent = Post("/write", JsonSerializer.Serialize(new Dictionary<string, string> { ["id"] = id, ["text"] = s })); box.Clear(); thinking = true; asked = DateTime.Now; words = ""; note = s; fade = 0; }
  void Step() {
    double melt = thinking || box.Text.Length > 0 || kick > .15 ? 0 : 1; cry += (melt - cry) * (melt > cry ? .025 : .14); double want = resting ? .12 : thinking ? 1.25 : .4; energy += (want - energy) * .08; kick *= .9; a += .045 * (.35 + energy + kick); fade = Math.Min(1, fade + .07); rise = Math.Min(1, rise + .09);
    if (state != null && state.IsCompleted) { if (state.Status == TaskStatus.RanToCompletion) { down = false; try { Read(state.Result); } catch { } } else down = true; state = null; }
    if (state == null && (DateTime.Now - looked).TotalMilliseconds > (thinking ? 300 : 2500)) { looked = DateTime.Now; try { state = H.GetStringAsync(U + "/state"); } catch { } }
    if (thinking && (DateTime.Now - asked).TotalSeconds > 40) { thinking = false; words = down ? "I can't reach the wall just now." : "I've lost my thread. Your words are safe on the wall."; fade = 0; }
    Invalidate(new Rectangle(0, 0, Width, S(390)));
  }
  void Read(string j) {
    using var d = JsonDocument.Parse(j); var r = d.RootElement; var m = r.GetProperty("mood"); health = m.GetProperty("health").GetString(); resting = m.GetProperty("resting").GetBoolean(); var st = m.GetProperty("stage").GetString(); int left = 0; if (r.TryGetProperty("fu", out var f) && f.ValueKind == JsonValueKind.Object) left = f.GetProperty("left").GetInt32();
    status = resting ? "I'm resting." : health == "RED" ? "Something is wrong with me. Please look at what I'm doing." : (st == "ask" ? "I'm asking what our books leave out." : st == "pick" ? "I'm choosing the best questions." : st == "open" ? "I'm looking for answers in our books." : "I'm getting on with small things.") + (left > 0 ? $" {left:N0} to go." : "") + (health == "AMBER" ? " One small thing is off. It can wait." : ""); if (!resting && health != "RED" && r.TryGetProperty("nag", out var ng) && ng.ValueKind == JsonValueKind.Object && DateTime.Now.Second % 24 >= 12) status = ng.GetProperty("say").GetString();
    if (id != "") { foreach (var x in r.GetProperty("marks").EnumerateArray()) if (x.GetProperty("stroke").GetString() == id && thinking) { words = x.GetProperty("text").GetString(); thinking = false; fade = 0; kick = 1; } foreach (var s in r.GetProperty("strokes").EnumerateArray()) if (s.GetProperty("id").GetString() == id && s.TryGetProperty("go", out var g) && g.ValueKind == JsonValueKind.True) bigger = true; }
  }
  bool bigger;
  protected override void OnPaint(PaintEventArgs e) {
    var g = e.Graphics; g.SmoothingMode = SmoothingMode.AntiAlias; g.TextRenderingHint = TextRenderingHint.ClearTypeGridFit; float cx = Width / 2f, cy = S(138), up = (float)(1 - Math.Pow(1 - rise, 3)), R = S(66) * (.55f + .45f * up) * (float)(1 + .035 * Math.Sin(a) + .05 * kick);
    Color hot = resting ? Color.FromArgb(150, 160, 225) : health == "RED" ? Color.FromArgb(235, 90, 90) : Color.FromArgb(255, 176, 84), deep = resting ? Color.FromArgb(60, 66, 130) : health == "RED" ? Color.FromArgb(130, 20, 34) : Color.FromArgb(196, 66, 34);
    using (var p = new GraphicsPath()) { float q = S(215) * (float)(1 + .05 * Math.Sin(a * .7) + .08 * kick); p.AddEllipse(cx - q, cy - q * .92f, 2 * q, 1.84f * q); using var b = new PathGradientBrush(p) { CenterPoint = new PointF(cx, cy), CenterColor = Color.FromArgb(105, deep), SurroundColors = new[] { Color.FromArgb(0, deep) } }; g.SetClip(new Rectangle(0, 0, Width, S(388))); g.FillPath(b, p); g.ResetClip(); }
    int N = 7; double m = cry * cry * (3 - 2 * cry), turn = a * .16; double[] cut = { .10, -.13, .06, -.05, .15, -.10, .02 };
    PointF At(double h, double q) => new PointF(cx + (float)(q * Math.Cos(h)), cy + (float)(q * Math.Sin(h)));
    double Corner(int v, int L) => R * (.52 + .115 * L) * (1 + cut[((v % N) + N + L) % N] * (.6 + .4 * Math.Sin(a * .5 + v + L)));
    double Ang(int v, int L) => turn + 2 * Math.PI * v / N + (L % 2) * Math.PI / N * .55;
    for (int L = 6; L >= 0; L--) {          // seven thin skins, each a little out of step: a body without a face. Every skin can be a cut stone or a flame, or something in between
      var pts = new PointF[14 * N]; double w = .055 + .05 * energy + .05 * kick; for (int v = 0; v < N; v++) { var c1 = At(Ang(v, L), Corner(v, L)); var c2 = At(Ang(v + 1, L), Corner(v + 1, L)); for (int n = 0; n < 14; n++) { double f = n / 14.0, h = Ang(v, L) + 2 * Math.PI / N * f, q = R * (.52 + .115 * L) * (1 + w * Math.Sin(3 * h + a + L * .55) + w * .7 * Math.Sin(5 * h - a * 1.3 + L) + w * .4 * Math.Sin(2 * h + a * .6 - L)); var s1 = At(h, q); pts[v * 14 + n] = new PointF((float)(s1.X * (1 - m) + (c1.X + (c2.X - c1.X) * f) * m), (float)(s1.Y * (1 - m) + (c1.Y + (c2.Y - c1.Y) * f) * m)); } }
      double u = L / 6.0; var c = Color.FromArgb(L == 0 ? 235 : (int)(120 - 88 * u), (int)(hot.R + (deep.R - hot.R) * u), (int)(hot.G + (deep.G - hot.G) * u), (int)(hot.B + (deep.B - hot.B) * u)); using var b = new SolidBrush(c); g.FillPolygon(b, pts); if (L > 0) { using var pen = new Pen(Color.FromArgb((int)(120 - 80 * u), hot), 1.1f * k); g.DrawPolygon(pen, pts); }
    }
    if (m > .02) foreach (int L in new[] { 6, 3, 0 }) for (int v = 0; v < N; v++) {          // the facets: each catches the light as the stone turns
        PointF p1 = At(Ang(v, L), Corner(v, L)), p2 = At(Ang(v + 1, L), Corner(v + 1, L)); double lit = Math.Cos((Ang(v, L) + Ang(v + 1, L)) / 2 + 2.2 + .25 * L); PointF[] f; if (L == 0) f = new[] { p1, p2, new PointF(cx + (float)(R * .06 * Math.Cos(a * .4)), cy - R * .05f) }; else f = new[] { p1, p2, At(Ang(v + 1, L - 3), Corner(v + 1, L - 3)), At(Ang(v, L - 3), Corner(v, L - 3)) };
        using var b = new SolidBrush(lit > 0 ? Color.FromArgb((int)(m * 120 * lit), 255, 244, 222) : Color.FromArgb((int)(m * 105 * -lit), deep.R / 3, deep.G / 3, deep.B / 3)); g.FillPolygon(b, f); using var pen = new Pen(Color.FromArgb((int)(m * 150), 255, 236, 205), k); g.DrawPolygon(pen, f); }
    for (int i = 0; i < 3; i++) { double h = -a * (1.1 + .23 * i) + i * 2.1, q = R * (1.22 + .13 * i); float z = S(3.4 - .7 * i); using var b = new SolidBrush(Color.FromArgb(235 - 60 * i, 255, 240, 205)); g.FillEllipse(b, cx + (float)(q * Math.Cos(h)) - z, cy + (float)(q * .9 * Math.Sin(h)) - z, 2 * z, 2 * z); }
    var box1 = new RectangleF(S(30), S(248), Width - S(60), S(first ? 112 : 136)); using var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center, Trimming = StringTrimming.EllipsisWord };
    string say = thinking ? note : words != "" ? words : down ? "The wall has stopped. My keeper will start it again within a quarter of an hour." : status; bool mine = thinking; float z1 = say.Length > 190 ? 12.5f : say.Length > 110 ? 14f : 16f; using (var fo = new Font("Candara", z1, mine ? FontStyle.Italic : FontStyle.Regular)) using (var br = new SolidBrush(Color.FromArgb((int)((mine ? 150 : 255) * fade * up), mine ? Dim : Bone))) g.DrawString(say, fo, br, box1, sf);
    if (bigger && words != "") { using var fo = new Font("Candara", 10.5f); using var br = new SolidBrush(Dim); g.DrawString("A bigger AI will answer this on the wall too.", fo, br, new RectangleF(S(30), S(232), Width - S(60), S(20)), sf); }
    if (first && !thinking) { using var fo = new Font("Candara", 11f, FontStyle.Italic); using var br = new SolidBrush(Dim); g.DrawString("Prefer an ordinary menu? Say \u201cold menu\u201d.", fo, br, new RectangleF(S(10), S(358), Width - S(20), S(28)), sf); }
    using var line = new Pen(Color.FromArgb(70, Bone), k); g.DrawLine(line, S(30), S(462), Width - S(30), S(462));
  }
  public string Try(string say, string file) { StartPosition = FormStartPosition.Manual; Location = new Point(-4000, -4000); Show(); Warm(); var w = System.Diagnostics.Stopwatch.StartNew(); while (w.Elapsed.TotalSeconds < 9) { Application.DoEvents(); System.Threading.Thread.Sleep(10); } string st = status; box.Text = say; Say(); w.Restart(); while (thinking && w.Elapsed.TotalSeconds < 45) { Application.DoEvents(); System.Threading.Thread.Sleep(10); } var took = w.Elapsed.TotalSeconds; while (w.Elapsed.TotalSeconds < took + 3) { Application.DoEvents(); System.Threading.Thread.Sleep(10); } using var b = new Bitmap(Width, Height); DrawToBitmap(b, new Rectangle(0, 0, Width, Height)); b.Save(file); Post("/write", "{\"id\":\"" + id + "\",\"text\":\"\"}").Wait(3000); return $"status: {st} | {took:0.0}s: {words}"; }
  public void Picture(string file, string said, string ans, bool think, string how, double energyNow, string typed) { StartPosition = FormStartPosition.Manual; Location = new Point(-4000, -4000); Show(); t.Stop(); rise = 1; fade = 1; a = 2.2 + energyNow; energy = energyNow; health = how == "RED" ? "RED" : "GREEN"; resting = how == "REST"; status = how == "REST" ? "I'm resting." : "I'm asking what our books leave out. 1,428 to go."; thinking = think; note = said; words = ans; box.Text = typed; kick = 0; cry = think ? .0 : typed != "" ? .35 : 1; first = said == "" && ans == ""; Refresh(); using var b = new Bitmap(Width, Height); DrawToBitmap(b, new Rectangle(0, 0, Width, Height)); b.Save(file); }
}
'@
$here = Split-Path ([object].Assembly.Location); $wf = Split-Path ([Windows.Forms.Form].Assembly.Location)
$refs = @(Get-ChildItem "$PSHOME\ref\*.dll" -EA SilentlyContinue | % FullName) ; if (-not $refs) { $refs = @('System.Runtime','System.Collections','System.Linq','System.Net.Http','System.Net.Primitives','System.Text.Json','System.Runtime.InteropServices','System.Private.Uri','netstandard') }
$refs += 'System.Windows.Forms','System.Drawing.Common','System.Windows.Forms.Primitives','System.Private.Windows.Core','System.Private.Windows.GdiPlus' | % { "$wf\$_.dll" } | ? { Test-Path $_ }
Add-Type -TypeDefinition $src -ReferencedAssemblies $refs -IgnoreWarnings
}
if ($Shot) { $e = [Ember]::new(); if ($env:EMBER_TRY) { $e.Try($env:EMBER_TRY, "$Shot\5.png"); exit }
  $e.Picture("$Shot\1.png", '', '', $false, 'WELL', .4, ''); $e.Picture("$Shot\2.png", 'a baby learns faster than the proudest wizard', '', $true, 'WELL', 1.25, ''); $e.Picture("$Shot\3.png", '', "A baby doesn't know it's learning. That's why it's faster, no one to slow it down with 'I already know that.'", $false, 'WELL', .5, 'then who teaches the wiz'); $e.Picture("$Shot\4.png", '', '', $false, 'REST', .12, '')
  "drew itself at $($e.DeviceDpi) dpi, $($e.Width) x $($e.Height)"; exit }
