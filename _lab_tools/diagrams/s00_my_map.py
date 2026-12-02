import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
OUT = "social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/"
d = Diagram(1100, 640, "My DevOps map: a sample, filled in by the end of the course",
            "Day 0 you write only the story word. Each time a session teaches that box, you add the real name, the session number and one command.")
stops = [
 ("1  Directory", "DNS (asked once, then cached)", "Sessions 5, 12", "dig atithi.example", "gray"),
 ("2  Roads, junctions", "internet, routers", "Sessions 5, 14", "traceroute <public-ip>", "gray"),
 ("3  Main gate", "internet gateway", "Session 14", "aws ec2 describe-internet-gateways", "blue"),
 ("4  Marshal", "load balancer", "Session 11", "aws elbv2 describe-target-health", "blue"),
 ("5  Door guard", "security group, port 443", "Sessions 10, 14", "aws ec2 describe-security-groups", "blue"),
 ("6  Stall", "container", "Sessions 21 to 25", "kubectl get pods", "green"),
 ("7  Records, warehouse", "database, object storage", "Sessions 12, 13", "aws s3 ls", "orange"),
 ("8  Control room", "monitoring (watches, not a stop)", "Sessions 15, 26", "aws cloudwatch describe-alarms", "purple"),
]
W, H = 245, 215
for i, (word, real, sess, cmd, c) in enumerate(stops):
    row, col = divmod(i, 4)
    x = 24 + col * (W + 24); y = 90 + row * (H + 20)
    d.zone(x, y, W, H, word, c)
    d.note(x + 16, y + 52, "Story word (day 0):", "#8a94a3")
    d.note(x + 16, y + 74, word[3:], keep=True)
    d.note(x + 16, y + 104, "Real name:", "#8a94a3")
    d.note(x + 16, y + 126, real, keep=True)
    d.note(x + 16, y + 152, "Where I learned it: " + sess, keep=True)
    d.note(x + 16, y + 180, "$ " + cmd, "#1f2a3a", keep=True)
d.note(24, 618, "The story words are written on day 0. Everything else is filled in by you, in your own handwriting, as each session ends. Photo of the page goes in your portfolio.", "#8a94a3")
d.save(OUT + "my-devops-map-sample.svg")
