import { bootstrapApplication } from '@angular/platform-browser';
import { importProvidersFrom } from '@angular/core';
import { provideHttpClient } from '@angular/common/http';
// IMPORTANTE: o AppComponent usa o IonicModule de '@ionic/angular' (build "clássico").
// Por isso o provider também precisa vir de '@ionic/angular' via IonicModule.forRoot(),
// que registra os web components (ion-input, ion-button, ion-toast...).
// Usar provideIonicAngular() de '@ionic/angular/standalone' aqui deixava os componentes
// sem registro: os campos de e-mail/senha não aceitavam digitação e os avisos (toasts) não apareciam.
import { IonicModule } from '@ionic/angular';
import { AppComponent } from './app/app.component';
import { addIcons } from 'ionicons';
import { homeOutline, searchOutline, folderOpenOutline, addCircleOutline, personOutline, personCircleOutline, logOutOutline, arrowBackOutline, businessOutline, schoolOutline, peopleOutline, checkmarkCircleOutline, timeOutline, alertCircleOutline, chevronForwardOutline, eyeOutline, filterOutline, briefcaseOutline, compassOutline, heartOutline, leafOutline, laptopOutline, gridOutline, closeOutline } from 'ionicons/icons';
addIcons({homeOutline,searchOutline,folderOpenOutline,addCircleOutline,personOutline,personCircleOutline,logOutOutline,arrowBackOutline,businessOutline,schoolOutline,peopleOutline,checkmarkCircleOutline,timeOutline,alertCircleOutline,chevronForwardOutline,eyeOutline,filterOutline,briefcaseOutline,compassOutline,heartOutline,leafOutline,laptopOutline,gridOutline,closeOutline});
bootstrapApplication(AppComponent,{providers:[importProvidersFrom(IonicModule.forRoot()),provideHttpClient()]}).catch(err=>console.error(err));
