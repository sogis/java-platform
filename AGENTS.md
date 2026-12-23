# SOGIS Java Platform

Das Repository verwaltet die gemeinsam getesteten Bibliotheksversionen. Hauptbranch main. Gradle Groovy, java-platform und maven-publish, kein Spring-Boot-Anwendungsplugin, keine Runtime, kein Container. Verwende den eingecheckten Gradle Wrapper 9.9.4 unter Red Hat OpenJDK 25. Halte den Build klein. Dokumentiere die Bedienung unabhängig vom Auftragspaket.

## Versionsvertrag

- ch.so.agi:java-platform:<Boot-Version>-<Revision>. Start mit 4.2.1-1. Die Revision beginnt pro Boot-Patchstand bei 1. Boot-Version nur einmal als Produktionswert definieren, getrennte Test-Sollwerte sind erwünscht.
- Importiere spring-boot-dependencies über api platform. Maven-POM und Gradle Module Metadata müssen für Gradle- und Maven-Verbraucher dieselbe Auswahl ergeben. Kein öffentliches enforcedPlatform. Keine pauschalen Pins für INTERLIS oder POI.
- Befristete Overrides brauchen Advisory, betroffene Module, Kompatibilitätstest, Begründung und Entfernungskriterium. Prüfe den tatsächlich aufgelösten Graphen. Ein Kandidat mit unerwartetem Ergebnis darf nicht veröffentlicht werden.
- Vor Abschluss Wrapper, generierte Metadaten, Gradle- und Maven-Verbraucher und Negativprobe prüfen. Keine externen Schreibzugriffe aus PRs. Feste Releases nie überschreiben. Keine Secrets in Logs, Build-Scans, Cache oder Git. Branchschutz respektieren. Keine Publikation ohne expliziten Auftrag.

## Maven-Zugriff

Für Deployments ausschliesslich SOGEO_MAVEN_USERNAME und SOGEO_MAVEN_PASSWORD verwenden. Releases nach https://jars.sogeo.services/releases und Versionen mit -SNAPSHOT nach https://jars.sogeo.services/snapshots publizieren. Für den Bezug von Maven Central und weiteren gespiegelt verfügbaren Quellen ausschliesslich https://jars.sogeo.services/maven-all mit SOGEO_MAVEN_MIRROR_USERNAME und SOGEO_MAVEN_MIRROR_PASSWORD verwenden. Nur java-platform publiziert die BOM. P6.1 bleibt strikt lokal.
