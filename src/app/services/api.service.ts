import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { Observable } from 'rxjs';

export interface UserSession { id: number; email: string; tipo: 'universitario'|'empresa'|'sociedade'; nome?: string; cidade?:string; instituicao?:string; nome_empresa?:string; cnpj?:string; area_atuacao?:string; telefone?:string; token?: string; }
export interface Category { id: number; nome: string; }
export interface Project {
 id:number; titulo:string; descricao:string; categoria:number|string; outra_categoria?:string; problema?:string; envolvidos?:string; medidas_tentadas?:string; recursos?:string; comentario?:string; publico?:boolean; status:'publicado'|'andamento'|'concluido'; accepted_by_id?:number|null; criado_por_id?:number|null;
}
@Injectable({providedIn:'root'})
export class ApiService {
 private base=environment.apiUrl.replace(/\/$/,'');
 constructor(private http:HttpClient){}
 perfis():Observable<any>{return this.http.get(`${this.base}/perfis/`)}
 login(data:any):Observable<any>{return this.http.post(`${this.base}/login/`,data)}
 register(tipo:string,data:any):Observable<any>{return this.http.post(`${this.base}/cadastro/${tipo}/`,data)}
 categories():Observable<Category[]>{return this.http.get<Category[]>(`${this.base}/categorias/`)}
 projects(status?:string):Observable<Project[]>{let p=new HttpParams();if(status)p=p.set('status',status);return this.http.get<Project[]>(`${this.base}/problems`,{params:p})}
 createProject(data:any):Observable<any>{return this.http.post(`${this.base}/problems`,data)}
 acceptProject(id:number,userId:number):Observable<any>{return this.http.patch(`${this.base}/problems/${id}/accept`,{accepted_by_id:userId})}
 completeProject(id:number,userId?:number):Observable<any>{return this.http.patch(`${this.base}/problems/${id}/complete`,{usuario_id:userId})}
 profile(id:number):Observable<any>{return this.http.get(`${this.base}/usuarios/${id}/`)}
 updateProfile(id:number,data:any):Observable<any>{return this.http.patch(`${this.base}/usuarios/${id}/`,data)}
 detail(id:number):Observable<any>{return this.http.get(`${this.base}/problems/${id}`)}
}
