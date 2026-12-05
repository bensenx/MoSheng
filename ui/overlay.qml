import QtQuick

Rectangle {
    id: root
    property string mode: "idle"
    property string statusMessage: ""
    property color indicator: "#decfee"
    property var levels: []
    property real phase: 0
    readonly property bool showMeter: mode === "recording"
    readonly property bool showDetail: mode === "error" || mode === "filtered" || mode === "loading"
    Accessible.role: Accessible.StaticText
    Accessible.name: statusMessage
    implicitHeight: Math.max(46, showDetail ? caption.implicitHeight + 20 : 0)
    color: "#28252c"
    radius: 13
    border.color: "#48424b"

    Image {
        id: brand
        objectName: "inkLogo"
        visible: root.showMeter
        anchors { left: parent.left; leftMargin: 12; verticalCenter: parent.verticalCenter }
        width: 26
        height: 30
        fillMode: Image.PreserveAspectFit
        source: "../assets/inkblock-reverse.png"
        smooth: true
        mipmap: true
    }

    Canvas {
        id: wave
        objectName: "needleWave"
        visible: root.showMeter
        anchors { left: brand.right; leftMargin: 12; right: parent.right; rightMargin: 13; verticalCenter: parent.verticalCenter }
        height: 32
        onAvailableChanged: if (available) requestPaint()
        onVisibleChanged: if (visible) requestPaint()
        Connections {
            target: root
            function onPhaseChanged() { wave.requestPaint() }
            function onLevelsChanged() { wave.requestPaint() }
        }
        onPaint: {
            const ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            const count = root.levels.length
            const pitch = width / Math.max(1, count)
            const mid = height / 2
            for (let i = 0; i < count; ++i) {
                const x = (i + 0.4) * pitch
                ctx.fillStyle = "#71667d"
                ctx.fillRect(x - 0.65, mid - 0.55, 1.3, 1.1)
                const a = root.levels[i]
                if (a < 0.025) continue
                const h = 2 + 23 * a
                ctx.save()
                ctx.translate(x + root.phase * pitch, mid - h / 2)
                ctx.scale(pitch * 0.43, h)
                ctx.globalAlpha = 1 - i / count * 0.35
                ctx.fillStyle = "#e0d0ec"
                ctx.beginPath()
                ctx.moveTo(-0.92, 0.055)
                ctx.lineTo(-0.39, 0)
                ctx.quadraticCurveTo(0.38, 0.014, 0.88, 0.07)
                ctx.quadraticCurveTo(0.48, 0.16, 0.49, 0.34)
                ctx.bezierCurveTo(0.53, 0.64, 0.35, 0.87, -0.15, 1)
                ctx.bezierCurveTo(-0.32, 0.89, -0.68, 0.74, -0.66, 0.57)
                ctx.lineTo(-0.64, 0.20)
                ctx.quadraticCurveTo(-0.61, 0.10, -0.92, 0.055)
                ctx.closePath()
                ctx.fill()
                ctx.restore()
            }
        }
    }

    Image {
        anchors.centerIn: parent
        width: 24
        height: 24
        visible: root.mode === "recognizing" || root.mode === "result"
        source: root.mode === "recognizing" ? "../assets/ink-transcribing.svg" : "../assets/ink-inserted.svg"
    }
    Text {
        id: caption
        anchors { left: parent.left; right: parent.right; leftMargin: 16; rightMargin: 16; verticalCenter: parent.verticalCenter }
        visible: root.showDetail
        text: root.statusMessage
        color: root.indicator
        font.pixelSize: 14
        horizontalAlignment: Text.AlignHCenter
        textFormat: Text.PlainText
        wrapMode: Text.Wrap
    }
}
