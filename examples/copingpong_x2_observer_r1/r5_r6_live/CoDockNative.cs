using System;
using System.Runtime.InteropServices;
public static class CoDockNative {
    [StructLayout(LayoutKind.Sequential)] public struct Rect { public int Left,Top,Right,Bottom; }
    [StructLayout(LayoutKind.Sequential)] public struct AppBarData { public int cbSize; public IntPtr hWnd; public uint callback; public uint edge; public Rect rect; public IntPtr param; }
    [StructLayout(LayoutKind.Sequential)] public struct MonitorInfo { public int cbSize; public Rect monitor,work; public uint flags; }
    [DllImport("shell32.dll")] static extern UIntPtr SHAppBarMessage(uint msg,ref AppBarData data);
    [DllImport("user32.dll")] static extern uint RegisterWindowMessage(string name);
    [DllImport("user32.dll")] static extern IntPtr MonitorFromWindow(IntPtr h,uint flags);
    [DllImport("user32.dll")] static extern bool GetMonitorInfo(IntPtr h,ref MonitorInfo info);
    [DllImport("user32.dll")] public static extern uint GetDpiForWindow(IntPtr h);
    [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h,IntPtr after,int x,int y,int w,int ht,uint flags);
    [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h,out Rect rect);
    [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h,uint msg,IntPtr w,IntPtr l);
    public static readonly uint Callback=RegisterWindowMessage("CoCivium.CoBarR5.AppBar");
    public static readonly uint TaskbarCreated=RegisterWindowMessage("TaskbarCreated");
    public static readonly uint StopRequest=RegisterWindowMessage("CoCivium.CoDesktop.R5.Stop");
    public static readonly uint ShowRequest=RegisterWindowMessage("CoCivium.CoDesktop.R5.ShowBrief");
    [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string className,string windowName);
    public static IntPtr FindBar() {return FindWindow(null,"CoCivium CoBar R5");}
    public static Rect WorkArea(IntPtr h) {var m=new MonitorInfo {cbSize=Marshal.SizeOf(typeof(MonitorInfo))};if(!GetMonitorInfo(MonitorFromWindow(h,2),ref m))throw new InvalidOperationException("Monitor unavailable");return m.work;}
    public static bool Registered=false;
    static bool placing=false;
    static AppBarData Data(IntPtr h) { return new AppBarData {cbSize=Marshal.SizeOf(typeof(AppBarData)),hWnd=h,callback=Callback,edge=3}; }
    public static void Register(IntPtr h) { if(Registered)return; var d=Data(h); if(SHAppBarMessage(0,ref d)==UIntPtr.Zero)throw new InvalidOperationException("AppBar registration refused"); Registered=true; }
    public static void Remove(IntPtr h) { if(!Registered)return; Registered=false; var d=Data(h);SHAppBarMessage(1,ref d); }
    public static Rect Place(IntPtr h,int dipHeight) {
        Rect current;GetWindowRect(h,out current);if(!Registered||placing)return current;
        placing=true;
        try {
            var m=new MonitorInfo {cbSize=Marshal.SizeOf(typeof(MonitorInfo))};
            if(!GetMonitorInfo(MonitorFromWindow(h,2),ref m))throw new InvalidOperationException("Monitor is unavailable");
            int height=(int)Math.Ceiling(dipHeight*Math.Max(96,GetDpiForWindow(h))/96.0);
            var d=Data(h);d.rect=m.monitor;d.rect.Top=d.rect.Bottom-height;
            SHAppBarMessage(2,ref d);d.rect.Top=d.rect.Bottom-height;SHAppBarMessage(3,ref d);
            SetWindowPos(h,new IntPtr(-1),d.rect.Left,d.rect.Top,d.rect.Right-d.rect.Left,d.rect.Bottom-d.rect.Top,0x10);
            return d.rect;
        } finally {placing=false;}
    }
    public static void Notify(IntPtr h,uint msg) { if(Registered){var d=Data(h);SHAppBarMessage(msg,ref d);} }
    public static void Fullscreen(IntPtr h,bool active) {SetWindowPos(h,new IntPtr(active?1:-1),0,0,0,0,0x13);}
}
