plugins {
    alias(libs.plugins.baselineprofile)
    alias(libs.plugins.android)
    alias(libs.plugins.compose)
}
android {
    namespace = "@PACKAGE@"
    compileSdk { version = release(37) { minorApiLevel = 1 } }
    defaultConfig {
        applicationId = "@PACKAGE@"
        minSdk = 35
        targetSdk = 37
        val code = (System.getenv("GITHUB_RUN_NUMBER") ?: "1").toLong() + @OFFSET@
        require(code in 1..2100000000)
        versionCode = code.toInt()
        versionName = code.toString()
    }
    androidResources { localeFilters += listOf("en", "uk") }
    buildFeatures { compose = true }
    testOptions { unitTests.isIncludeAndroidResources = true }
    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"))
        }
    }
    lint { warningsAsErrors = true }
}
dependencies {
    implementation(project(":family"))
    implementation(libs.profileinstaller)
    if (providers.gradleProperty("measureApp").orNull == project.name) baselineProfile(project(":benchmark"))
    implementation(platform(libs.compose.bom))
    testImplementation(libs.junit)
    testImplementation(libs.robolectric)
    testImplementation(platform(libs.compose.bom))
    testImplementation(libs.compose.ui.test.junit4)
    debugImplementation(libs.compose.ui.test.manifest)
}

baselineProfile {
    automaticGenerationDuringBuild = false
    saveInSrc = true
}
if (providers.gradleProperty("measureApp").orNull == project.name) {
    android.sourceSets["main"].java.srcDir("src/performance/java")
    android.sourceSets.matching { it.name == "benchmarkRelease" || it.name == "nonMinifiedRelease" }.all {
        manifest.srcFile("src/performance/AndroidManifest.xml")
    }
}

composeCompiler {
    reportsDestination.set(layout.buildDirectory.dir("reports/compose"))
    metricsDestination.set(layout.buildDirectory.dir("reports/compose"))
}
