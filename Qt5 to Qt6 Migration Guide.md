# Qt5 to Qt6 Migration Guide

## Table of Contents
- [Overview](#overview)
- [Core Module Changes](#core-module-changes)
- [GUI Module Changes](#gui-module-changes)
- [Widgets Module Changes](#widgets-module-changes)
- [Network Module Changes](#network-module-changes)
- [Multimedia Module Changes](#multimedia-module-changes)
- [Positioning Module Changes](#positioning-module-changes)
- [Quick/QML Module Changes](#quickqml-module-changes)
- [Removed Modules](#removed-modules)
- [Build System Changes](#build-system-changes)
- [General Best Practices](#general-best-practices)

## Core Module Changes

### QStringRef → QStringView
**Qt5 Code:**
```cpp
void processString(const QStringRef &ref) {
    if (ref.startsWith("prefix")) {
        // process
    }
}

QString str = "example";
QStringRef ref = str.midRef(2, 3);
```

**Qt6 Code:**
```cpp
void processString(QStringView view) {
    if (view.startsWith("prefix")) {
        // process
    }
}

QString str = "example";
QStringView view = QStringView(str).mid(2, 3);
```

### QHash/QMap Iterator Changes
**Qt5 Code:**
```cpp
QHash<QString, int> hash;
// Java-style iterators
QHashIterator<QString, int> it(hash);
while (it.hasNext()) {
    it.next();
    qDebug() << it.key() << it.value();
}
```

**Qt6 Code:**
```cpp
QHash<QString, int> hash;
// STL-style iterators preferred
for (auto it = hash.constBegin(); it != hash.constEnd(); ++it) {
    qDebug() << it.key() << it.value();
}

// Or range-based for loop
for (const auto &[key, value] : hash.asKeyValueRange()) {
    qDebug() << key << value;
}
```

### QTextCodec → QTextConverter/QStringEncoder/QStringDecoder
**Qt5 Code:**
```cpp
QTextCodec *codec = QTextCodec::codecForName("UTF-8");
QByteArray encoded = codec->fromUnicode(string);
QString decoded = codec->toUnicode(data);
```

**Qt6 Code:**
```cpp
QStringEncoder encoder("UTF-8");
QByteArray encoded = encoder(string);

QStringDecoder decoder("UTF-8");
QString decoded = decoder(data);
```

### QVariant API Changes
**Qt5 Code:**
```cpp
QVariant var(42);
if (var.type() == QVariant::Int) {
    int value = var.toInt();
}
```

**Qt6 Code:**
```cpp
QVariant var(42);
if (var.typeId() == QMetaType::Int) {
    int value = var.toInt();
}
// Or better, use modern approach
if (var.canConvert<int>()) {
    int value = var.value<int>();
}
```

## GUI Module Changes

### QPixmapCache Changes
**Qt5 Code:**
```cpp
QPixmap pm;
if (QPixmapCache::find("key", pm)) {
    // use pixmap
}
QPixmapCache::insert("key", pixmap);
```

**Qt6 Code:**
```cpp
QPixmap pm;
if (QPixmapCache::find("key", &pm)) {
    // use pixmap
}
QPixmapCache::insert("key", pixmap);
```

### QFont Weight Enumeration
**Qt5 Code:**
```cpp
QFont font;
font.setWeight(QFont::Bold);
font.setWeight(75); // numeric weight
```

**Qt6 Code:**
```cpp
QFont font;
font.setWeight(QFont::Weight::Bold);
font.setWeight(QFont::Weight::ExtraBold); // Use enum values
```

### QWheelEvent Constructor Changes
**Qt5 Code:**
```cpp
QWheelEvent *event = new QWheelEvent(
    pos, globalPos, pixelDelta, angleDelta, 
    buttons, modifiers, phase, inverted
);
```

**Qt6 Code:**
```cpp
QWheelEvent *event = new QWheelEvent(
    pos, globalPos, pixelDelta, angleDelta, 
    buttons, modifiers, phase, inverted, 
    Qt::ScrollBegin // additional parameter
);
```

## Widgets Module Changes

### QAction Constructor Changes
**Qt5 Code:**
```cpp
QAction *action = new QAction("&Open", this);
QAction *iconAction = new QAction(icon, "&Save", this);
```

**Qt6 Code:**
```cpp
QAction *action = new QAction("&Open", this);
QAction *iconAction = new QAction(icon, "&Save", this);
// No change in basic usage, but some overloads removed
```

### QApplication Attribute Changes
**Qt5 Code:**
```cpp
QApplication::setAttribute(Qt::AA_EnableHighDpiScaling);
QApplication::setAttribute(Qt::AA_UseHighDpiPixmaps);
```

**Qt6 Code:**
```cpp
// These attributes are enabled by default in Qt6
// and the setAttribute calls can be removed
QApplication app(argc, argv);
```

### QHeaderView::sectionClicked Signal
**Qt5 Code:**
```cpp
connect(headerView, SIGNAL(sectionClicked(int)), 
        this, SLOT(onSectionClicked(int)));
```

**Qt6 Code:**
```cpp
connect(headerView, &QHeaderView::sectionClicked,
        this, &MyClass::onSectionClicked);
// Signal signature unchanged, but use modern connect syntax
```

## Network Module Changes

### QNetworkAccessManager SSL Configuration
**Qt5 Code:**
```cpp
QNetworkRequest request(url);
QSslConfiguration config = request.sslConfiguration();
config.setProtocol(QSsl::TlsV1_2);
request.setSslConfiguration(config);
```

**Qt6 Code:**
```cpp
QNetworkRequest request(url);
QSslConfiguration config = request.sslConfiguration();
config.setProtocol(QSsl::TlsV1_2OrLater); // Updated enum values
request.setSslConfiguration(config);
```

### QNetworkReply Error Handling
**Qt5 Code:**
```cpp
connect(reply, SIGNAL(error(QNetworkReply::NetworkError)),
        this, SLOT(handleError(QNetworkReply::NetworkError)));
```

**Qt6 Code:**
```cpp
connect(reply, &QNetworkReply::errorOccurred,
        this, &MyClass::handleError);
// Signal renamed from error() to errorOccurred()
```

## Multimedia Module Changes

### QCamera API Complete Rewrite
**Qt5 Code:**
```cpp
QCamera *camera = new QCamera;
QCameraViewfinder *viewfinder = new QCameraViewfinder;
camera->setViewfinder(viewfinder);
camera->start();
```

**Qt6 Code:**
```cpp
QMediaCaptureSession captureSession;
QCamera camera;
QVideoWidget videoWidget;

captureSession.setCamera(&camera);
captureSession.setVideoOutput(&videoWidget);
camera.start();
```

### QMediaPlayer API Changes
**Qt5 Code:**
```cpp
QMediaPlayer *player = new QMediaPlayer;
player->setMedia(QUrl::fromLocalFile("/path/to/file.mp4"));
player->play();
```

**Qt6 Code:**
```cpp
QMediaPlayer *player = new QMediaPlayer;
player->setSource(QUrl::fromLocalFile("/path/to/file.mp4"));
player->play();
// setMedia() renamed to setSource()
```

## Positioning Module Changes

### QGeoPositionInfoSource Changes
**Qt5 Code:**
```cpp
QGeoPositionInfoSource *source = QGeoPositionInfoSource::createDefaultSource(this);
connect(source, SIGNAL(positionUpdated(QGeoPositionInfo)),
        this, SLOT(positionUpdated(QGeoPositionInfo)));
```

**Qt6 Code:**
```cpp
QGeoPositionInfoSource *source = QGeoPositionInfoSource::createDefaultSource(this);
connect(source, &QGeoPositionInfoSource::positionUpdated,
        this, &MyClass::positionUpdated);
// API largely unchanged, but use modern connect syntax
```

## Quick/QML Module Changes

### QQmlApplicationEngine URL Loading
**Qt5 Code:**
```cpp
QQmlApplicationEngine engine;
engine.load(QUrl(QStringLiteral("qrc:/main.qml")));
```

**Qt6 Code:**
```cpp
QQmlApplicationEngine engine;
engine.loadFromModule("MyApp", "Main");
// Or still use load() for backward compatibility
engine.load(QUrl(QStringLiteral("qrc:/main.qml")));
```

### QML Import Syntax Changes
**Qt5 QML:**
```qml
import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15
```

**Qt6 QML:**
```qml
import QtQuick 6.0
import QtQuick.Controls 6.0
import QtQuick.Layouts 6.0
```

## Removed Modules

### Qt5 Modules No Longer Available in Qt6

#### QTextCodec Replacement
**Qt5 Code:**
```cpp
#include <QTextCodec>
QTextCodec *codec = QTextCodec::codecForName("ISO-8859-1");
```

**Qt6 Code:**
```cpp
#include <QStringConverter>
auto encoding = QStringConverter::encodingForName("ISO-8859-1");
QStringDecoder decoder(encoding.value());
```

#### Qt Script → Qt QML
**Qt5 Code:**
```cpp
#include <QScriptEngine>
QScriptEngine engine;
QScriptValue result = engine.evaluate("1 + 1");
```

**Qt6 Alternative:**
```cpp
#include <QJSEngine>
QJSEngine engine;
QJSValue result = engine.evaluate("1 + 1");
```

#### Qt XML Patterns (No Direct Replacement)
**Qt5 Code:**
```cpp
#include <QXmlQuery>
QXmlQuery query;
query.setQuery("//book/title");
```

**Qt6 Alternative:**
Use QXmlStreamReader/Writer or third-party XML libraries.

## Build System Changes

### CMake Migration (Recommended)

**Qt5 CMakeLists.txt:**
```cmake
cmake_minimum_required(VERSION 3.5)
find_package(Qt5 COMPONENTS Core Widgets REQUIRED)

add_executable(myapp main.cpp)
target_link_libraries(myapp Qt5::Core Qt5::Widgets)
```

**Qt6 CMakeLists.txt:**
```cmake
cmake_minimum_required(VERSION 3.16)
find_package(Qt6 COMPONENTS Core Widgets REQUIRED)

qt_add_executable(myapp main.cpp)
target_link_libraries(myapp Qt6::Core Qt6::Widgets)
```

### qmake Updates
**Qt5 .pro file:**
```pro
QT += core widgets network
TARGET = myapp
TEMPLATE = app
```

**Qt6 .pro file:**
```pro
QT += core widgets network
TARGET = myapp
TEMPLATE = app
# May require CONFIG += c++17
```

## General Best Practices

### 1. Use Modern C++ Features
```cpp
// Prefer auto and range-based loops
for (const auto &item : container) {
    // process item
}

// Use std::optional instead of nullable pointers where appropriate
std::optional<QString> getValue();
```

### 2. Update Signal-Slot Connections
```cpp
// Prefer new-style connections
connect(sender, &Sender::signal, receiver, &Receiver::slot);

// Instead of old-style
connect(sender, SIGNAL(signal()), receiver, SLOT(slot()));
```

### 3. Header Includes
Some headers have been reorganized:
```cpp
// Qt5
#include <QtGui/QGuiApplication>

// Qt6 - same include paths generally work
#include <QtGui/QGuiApplication>
```

### 4. Version Detection in Code
```cpp
#if QT_VERSION >= QT_VERSION_CHECK(6, 0, 0)
    // Qt6-specific code
#else
    // Qt5 fallback code
#endif
```

